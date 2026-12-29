---
title: Adaptive Agent Memory Research on ALFWorld
source_url: https://github.com/krapcys1-maker/adaptive-agent-memory-research/tree/4d0401eddb40d6917959c79d6eeeb8f72d78f52d/data/lab/alfworld-confirm-285-qwen35-9b
source_revision: 4d0401eddb40d6917959c79d6eeeb8f72d78f52d
date: 2026-12-29
type: authored-source-summary
benchmark_id: alfworld
evidence_class: affiliated_evaluation
---

# Adaptive Agent Memory Research on ALFWorld

How much does selecting a relevant example add once an agent already has examples of the right task type? The maintainer who submitted [#54](https://github.com/Snseam/awesome-agent-memory/issues/54) reports a four-condition experiment on December 17–18. This is a use of ALFWorld to study procedural memory. The [claims ledger](../claims/claims.yaml) records one event, `adaptive-agent-memory-alfworld-2026-12`. There is no new benchmark in the [seed inventory](../index.md#seed-inventory).

The [project license notice](https://github.com/krapcys1-maker/adaptive-agent-memory-research/blob/4d0401eddb40d6917959c79d6eeeb8f72d78f52d/README.md#L368-L370) lists CC BY 4.0 for its documentation and data, Apache-2.0 for code and separate terms for third-party material. The tables below summarize the authors' published records with recalculated totals and intervals.

## What the controls change

The [plan](https://github.com/krapcys1-maker/adaptive-agent-memory-research/blob/4d0401eddb40d6917959c79d6eeeb8f72d78f52d/tools/alfworld_ladder/rule_v2/CONFIRM_PLAN.md#L21-L42) specifies Qwen3.5-9B comparisons on 285 games in 91 rooms from the training split. The [authors report](https://github.com/krapcys1-maker/adaptive-agent-memory-research/blob/4d0401eddb40d6917959c79d6eeeb8f72d78f52d/data/lab/alfworld-confirm-285-qwen35-9b/README.md#L3-L8) that they had not previously played these games in a study. They had analyzed the starting states offline. Each condition has three repeats per game, or 855 episodes. The agent receives fixed examples and a list of admissible actions.

| Material supplied | Wins within 20 steps | Wins within 50 steps |
|---|---:|---:|
| None | 400 | 555 |
| Neutral filler of similar length | 416 | 558 |
| Two random examples of the same task type | 580 | 724 |
| Two examples retrieved by goal similarity | 649 | 738 |

The [episode table](https://github.com/krapcys1-maker/adaptive-agent-memory-research/blob/4d0401eddb40d6917959c79d6eeeb8f72d78f52d/data/lab/alfworld-confirm-285-qwen35-9b/per_episode.csv) contains all 3,420 unique game, repeat and condition combinations. Its SHA-256 is `3bbe224475976524a11d751f946188cc159279ad0e431d8f2eb4905c111472ac`. The review recomputed both outcomes from the winning step, then averaged the three repeats within each game before comparing conditions. The [reported estimates](https://github.com/krapcys1-maker/adaptive-agent-memory-research/blob/4d0401eddb40d6917959c79d6eeeb8f72d78f52d/data/lab/alfworld-confirm-285-qwen35-9b/report.json#L20-L91) agree to the displayed precision.

## What the comparisons support

The four confirmatory contrasts use 98.75% intervals to share a 5% error budget. Each interval takes the wider half-width from the game-level and room-clustered estimates. Differences below are percentage points in favor of goal retrieval.

| Control | Step budget | Difference | Interval |
|---|---:|---:|---:|
| None | 20 | +29.12 | [22.17, 36.07] |
| Filler | 20 | +27.25 | [19.79, 34.71] |
| Random same-type examples | 20 | +8.07 | [2.39, 13.75] |
| None | 50 | +21.40 | [13.78, 29.03] |

The plan [lists the 50-step comparison with random same-type examples as descriptive](https://github.com/krapcys1-maker/adaptive-agent-memory-research/blob/4d0401eddb40d6917959c79d6eeeb8f72d78f52d/tools/alfworld_ladder/rule_v2/CONFIRM_PLAN.md#L110-L111). The [difference](https://github.com/krapcys1-maker/adaptive-agent-memory-research/blob/4d0401eddb40d6917959c79d6eeeb8f72d78f52d/data/lab/alfworld-confirm-285-qwen35-9b/report.json#L304-L318) is +1.64 points, with a 95% interval of [−1.68, 4.96]. The evidence for faster completion depends on the control and budget.

- **Length.** Filler differed from the retrieved pair by at most five tokens and matched exactly in 36 of 285 games. The random examples differed from the retrieved pair by more than 3% in 43 games. Length matching was approximate.
- **Environment.** The authors [flag 29 wins](https://github.com/krapcys1-maker/adaptive-agent-memory-research/blob/4d0401eddb40d6917959c79d6eeeb8f72d78f52d/data/lab/alfworld-confirm-285-qwen35-9b/README.md#L50-L57) where the environment ended the game before final placement. Their additional check counts those episodes as losses. The table above uses the published environment outcomes.
- **Scoring.** In the authors' [one-sided sensitivity check](https://github.com/krapcys1-maker/adaptive-agent-memory-research/blob/4d0401eddb40d6917959c79d6eeeb8f72d78f52d/data/lab/alfworld-confirm-285-qwen35-9b/README.md#L58-L63), counting all 28 flagged copies as losses reduces the 20-step advantage over random examples to +4.80 points [−1.04, 10.63]. This tests robustness without deciding those wins were invalid.
- **Scope.** The [authors' limitations](https://github.com/krapcys1-maker/adaptive-agent-memory-research/blob/4d0401eddb40d6917959c79d6eeeb8f72d78f52d/data/lab/alfworld-confirm-285-qwen35-9b/README.md#L93-L110) describe fixed examples and unavailable action and answer traces. The arithmetic check cannot establish the timing of the plan, replay the episodes or show that an agent learned what to store. Compare [FrontierMemory](../frontiermemory.md) for a protocol that separately evaluates memory generation. No upstream code or models were run.
