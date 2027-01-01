# PLI scores, edition 1

A score answers a stated question under a frozen profile. Publish the numbers needed to reproduce it, including the units, observations, exclusions, anchors, weights and scoring code. Repeat the calculation on the same evidence and get exactly the same points and ranks. Repeat the experiment and the observations can change.

## What gets a score?

| Dimension | Observation | Where it counts |
| --- | --- | --- |
| Runtime | Median batch nanoseconds for each specified kernel and dataset | 50% of `balanced-v1` |
| Build | Median clean build nanoseconds for each fixed project, including linking, offline with dependencies present and no incremental outputs | 25% |
| Memory | Median peak resident bytes of the workload process in independent process-lifetime passes, including runtime and input | 25% |
| Portability | Fraction of a frozen OS, ISA and ABI matrix that builds and passes the same conformance suite | Separate score |
| Syntax | Parser-based measurements on a frozen corpus, such as token count, control-flow nesting and coverage of specified constructs | Separate scores by named measurement |
| Other measurements | Startup, incremental builds, allocation volume, binary size, energy and applicable hardware events | Separate scores when the unit, direction and reference are defensible |

These weights are a versioned editorial choice, not a universal law. First compare the individual dimensions. Do not call short code readable, or high IPC intrinsically good. Publish counters without a score when a direction would be arbitrary. State the tokenizer, parser version, grammar mappings, treatment of macros and generated code, task equivalence and permitted library calls before scoring syntax. Expressiveness needs an operational definition, not a character count.

Show ownership, garbage collection, bounds checks, manual allocation and unsafe capabilities as **descriptive traits**. Measure their effects, not the presence of a design choice. Peak process memory is not total bytes allocated, heap size or the kernel's incremental cost. Never silently substitute one for another.

## Freeze the comparison first

One edition of a profile fixes the campaign, [comparison scope](methodology.md#comparing-evidence), languages and toolchain policy, required cells per dimension, units, estimators, references and scoring rules **before** examining results. A cell is one specified task, input and metric. Compare the same cells for every candidate. Never select a language's best context, target or compiler after seeing timings. Publish independent profiles for different goals, execution contexts and machines. Portability alone intentionally varies the target across its declared matrix.

Use a positive integer anchor `r` in the same units as each nonnegative integer observation `x`. An anchor is a named, frozen reference value from a specified calibration, not the fastest current entry or a rolling cohort average. A new competitor cannot change existing points. Changes to references, weights, required tasks, parsers or scoring definitions require a new edition. Do not compare ranks across editions.

## Arithmetic

Scores range from 0 to 1,000 points. Compute integer **millipoints** throughout. `round(n/d)` means integer division of `n + floor(d/2)` by `d`, with a positive denominator and no intermediate overflow.

- Lower is better: `round(1_000_000 × r / (r + x))`.
- Higher is better: `round(1_000_000 × x / (r + x))`.
- Coverage: `round(1_000_000 × passed / required)`, with `0 ≤ passed ≤ required` and `required > 0`. Unknown test status is missing, not a failed test.
- A dimension is the rounded arithmetic mean of its required cell millipoints. Each declared cell gets equal weight. Replicates, additional compiler configurations and duplicate submissions do not create extra cells.
- `balanced-v1` is `round((2 × runtime + build + memory) / 4)` in millipoints. No other dimension affects it.

For example, a runtime at half its anchor earns 666.667 points. Build time at parity earns 500.000 and memory at twice its anchor earns 333.333. The overall score is **541.667**. This is a worked example, not benchmark data.

## Eligibility and ranking

Only complete, verified, qualified evidence is eligible for a published rank. Missing, unsupported, failed, unreviewed or incompatible evidence has no points, not zero. Publish the reason and coverage. A missing required cell withholds its dimension and any dependent aggregate, without reweighting. An available independent dimension may still be ranked. A local lab run never qualifies.

Within a profile, rank each eligible cell, dimension and overall score separately. Rank is one plus the number of eligible scores strictly higher in millipoints. Ties share a rank (`1, 2, 2, 4`), with language ID ascending for display only. Do not break ties with extra precision. Show uncertainty and practical equivalence beside the point estimate. A difference in ordinal position alone does not establish a performance difference.

This contract defines arithmetic and eligibility, not a live leaderboard. Publication requires a frozen manifest, qualified machines, public raw evidence and reproducible analysis for each required cell.
