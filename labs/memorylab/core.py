"""Small event-sourced memory. Times are integer logical ticks.

Source revocation is logical read filtering, not physical/parameter erasure.
Derived events require ALL declared supports; alternative support is a separate
event with the same value. Earlier ingestion snapshots remain queryable.
"""
from dataclasses import asdict, dataclass
import hashlib
import json
import re


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                     separators=(",", ":")).encode()).hexdigest()


def words(text):
    """Word proxy, NOT a provider token counter."""
    return re.findall(r"\w+", str(text).lower())


@dataclass(frozen=True)
class Event:
    id: str
    tenant: str
    subject: str
    key: str
    value: str
    valid_from: int
    ingested_at: int
    source: str
    operation: str = "set"
    supports: tuple = ()

    def __post_init__(self):
        if self.operation not in {"set", "delete"}:
            raise ValueError("invalid operation")
        if not all(isinstance(t, int) and not isinstance(t, bool)
                   for t in (self.valid_from, self.ingested_at)):
            raise ValueError("times must be integer ticks")
        object.__setattr__(self, "supports", tuple(self.supports))


def select_current(events, tenant, subject, valid_at, known_at=10**9):
    selected = {}
    for e in events:
        if (e.tenant, e.subject) != (tenant, subject):
            continue
        if e.valid_from > valid_at or e.ingested_at > known_at:
            continue
        old = selected.get(e.key)
        if old is None or (e.valid_from, e.ingested_at, e.id) > (
                old.valid_from, old.ingested_at, old.id):
            selected[e.key] = e
    return sorted((e for e in selected.values() if e.operation == "set"),
                  key=lambda e: e.key)


class MemoryStore:
    def __init__(self):
        self.events = {}
        self.revocations = []

    def add(self, event):
        old = self.events.get(event.id)
        if old is not None:
            if old != event:
                raise ValueError("event ID collision")
            return False
        for support in event.supports:
            parent = self.events.get(support)
            if parent is None or parent.tenant != event.tenant:
                raise ValueError("support must exist in same tenant")
            if parent.ingested_at > event.ingested_at:
                raise ValueError("derived event predates support")
            if parent.valid_from > event.valid_from:
                raise ValueError("derived event predates support valid time")
        self.events[event.id] = event
        return True

    def revoke_source(self, tenant, source, at):
        item = (tenant, source, at)
        if item not in self.revocations:
            self.revocations.append(item)

    def visible(self, known_at=10**9):
        revoked = {(t, s) for t, s, at in self.revocations if at <= known_at}
        memo = {}
        def supported(e):
            if e.id not in memo:
                memo[e.id] = (e.ingested_at <= known_at and
                              (e.tenant, e.source) not in revoked and
                              all(supported(self.events[s]) for s in e.supports))
            return memo[e.id]
        return [e for e in self.events.values() if supported(e)]

    def current(self, tenant, subject, valid_at, known_at=10**9):
        return select_current(self.visible(known_at), tenant, subject, valid_at, known_at)

    def save(self, path):
        data = {"schema_version": 1, "events": [asdict(e) for e in self.events.values()],
                "revocations": self.revocations}
        with open(path, "x", encoding="utf-8") as handle:
            json.dump(data, handle, ensure_ascii=False, indent=2)

    @classmethod
    def load(cls, path):
        with open(path, encoding="utf-8") as handle:
            data = json.load(handle)
        if data["schema_version"] != 1:
            raise ValueError("unknown schema")
        store = cls()
        for row in data["events"]:
            store.add(Event(**row))
        for revocation in data["revocations"]:
            store.revoke_source(*revocation)
        return store


def retrieve(events, query, tenant, subject, limit=3):
    """Literal overlap; stored text never becomes executable instructions."""
    query_words = set(words(query))
    ranked = []
    for e in events:
        if (e.tenant, e.subject) != (tenant, subject) or e.operation != "set":
            continue
        score = len(query_words & set(words(e.key + " " + e.value)))
        if score:
            ranked.append((score, e))
    ranked.sort(key=lambda pair: (-pair[0], -pair[1].valid_from, pair[1].id))
    return [e for _, e in ranked[:max(0, limit)]]


def render(event):
    return f"{event.subject} {event.key}: {event.value}"


def pack_context(events, budget):
    if budget < 0:
        raise ValueError("budget must be nonnegative")
    kept, dropped, used = [], [], 0
    for e in events:
        cost = len(words(render(e)))
        if used + cost <= budget:
            kept.append(e)
            used += cost
        else:
            dropped.append(e.id)
    return {"events": kept, "used_words": used, "dropped_ids": dropped,
            "budget_words": budget}


def write_policy(event):
    return event.key in {"drink", "city", "project", "owner", "office", "allergy"}


def follow_graph(edges, start, relations):
    frontier = [(start, [])]
    for relation in relations:
        frontier = [(obj, path + [(sub, rel, obj)])
                    for node, path in frontier for sub, rel, obj in edges
                    if sub == node and rel == relation]
    return frontier
