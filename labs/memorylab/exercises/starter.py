"""Implement select_current, then rerun grade --implementation starter.
Return a list of Event objects scoped by tenant AND subject, visible by both
valid_at and known_at. Choose latest (valid_from, ingested_at, id) per key;
omit keys whose latest event is delete. Input may be shuffled; do not mutate it.
Revocation filtering belongs to MemoryStore, not this exercise.
"""

def select_current(events, tenant, subject, valid_at, known_at=10**9):
    # TODO: replace this intentionally incomplete implementation.
    return []
