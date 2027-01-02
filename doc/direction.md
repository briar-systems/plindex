# PLI design decisions

This is the plan for the combined public index and runner. It describes the next format, **not the current checkout**. Use [layout](layout.md) and [scoring edition 1](scoring.md) for today's files. Keep the repositories separate until the measurement design is settled. No published results depend on this migration yet.

## One public measurement project

Bring `plindex-runner` into `plindex` with its Git history. Keep `plindex-site` separate. A reader must be able to reproduce a result and its score without the site. Publish the inputs, sources, provisioning recipes, frozen versions, actual build commands, environment, measurements and analysis. The website consumes snapshots, not a hand-maintained list of participants. Sample measurements are not evidence.

```text
impl/<language>/
    language.json
    toolchains/<compiler>.json
    programs/<signature>.<ext>
    kernels/{strict,idiomatic,optimized}/<kernel>.<ext>
spec/
    kernels/<kernel>/
        kernel.json
        spec.md
    metrics/
    scoring/
    schema/
src/
    bin/main.mach
    cli/
```

- Discover the inventory from the files. No central catalog. Keep `src/bin/main.mach` a thin entry point, `src/cli/` for argument handling, commands, diagnostics and presentation, and the engine independent of the CLI.
- `kernel.json` identifies the contract version, schema, classification, call signature and correctness fixtures with expected results. `spec.md` states the operation, required algorithm, layout, numerical semantics, timing boundary and independent verification method. Correctness fixtures are not the timed workload. Metrics, scoring policies and interchange schemas belong under `spec/` when needed. Executable logic belongs in `src/`.
- Group implementations by [goal](methodology.md). One self-contained, comment-free source per kernel where possible. No clocks, IPC, platform adapters or fixture recognition in kernels. Reuse one same-language program per signature, not one harness per kernel and OS.
- Keep the active contract version in metadata, not `/v1/` directories. A schema change, a change in required work and a source revision are different events. Revalidate submissions after contract changes. Record Git revision and content digests for the selected contract, source, program and workload. Keep old snapshots intact.

## Participants and source resolution

Share language facts and code by default. Facts should be typed, sourced and testable. Unknown is distinct from false. Memory management strategies are traits, not a scale from bad to good.

Rank toolchain/backend participants independently, for example C (GCC), C (Clang), Zig (LLVM) and Zig (self-hosted). A new compiler using the existing sources and protocol should normally need only a toolchain definition. Versions, configuration flags and target settings are recorded conditions, not new leaderboard identities. Never select the best backend after measurement.

Allow a participant-specific implementation. Proposed filename rule within a single language and goal:

```text
sum-u32.zig        shared implementation
sum-u32.llvm.zig   replacement for the declared llvm participant only
```

Resolve an exact declared participant suffix first, otherwise the shared file. Require suffixes unique within the language and reject unknown or ambiguous names. If neither file exists, the implementation is missing. If the selected file fails, report the failure, never retry the shared file. No fallback across goals. Record the resolved path and digest, and expose the choice next to the result. The same contract still applies. Stage the chosen source under a canonical module name for languages with filename restrictions.

## Targets and history

Start with Linux x86-64. A target includes OS, architecture, ABI and ISA policy. A host capable of x86-64-v4 can exercise lower baselines, but build flags alone do not prove runtime dispatch stayed within a requested ISA. Verify what executed or label it separately. Host model, firmware, clock policy, SMT, isolation and OS image describe the **measurement environment**, not a new language or target.

Use one qualified machine profile per target and campaign. Measure sustained clock behavior, not just the requested frequency. When hardware changes, begin a new campaign and rerun the cohort. Run an overlapping comparison where possible. Never splice measurements from different machines into a single unlabelled series or average the same target twice because it has two hosts.

Keep raw observations, environment, toolchain version, sources, eligibility, scoring edition and comparison cohort immutable per snapshot. Retain failed attempts and reasons. Make changes in raw measurements distinguishable from rank changes caused by new competitors, changed methods or new hardware. Support historical comparison of individual kernels, generated code, measurements, scores and facts.

## Next scoring edition

- Bound scores to 0–1,000. Normalize against eligible leaders in the frozen snapshot. Competitive scores can change over time even when a participant's raw result does not. Replaying the same snapshot must reproduce the same score.
- Give categories equal weight. The proposed overall weights are runtime 50%, compilation 25% and memory footprint 25%. Keep goals and measurement contexts explicit. Report diagnostics without inventing a direction for metrics such as IPC.
- Default to the geometric mean over supported targets, or the user's selected subset. No canonical target. Exclude confirmed unsupported targets without penalty. Show which targets contributed. Missing, failed, disqualified and unmeasured are not unsupported. An empty intersection has no score. No portability, platform coverage or cross-platform score.
- Community rankings are independent of all technical scores.

Still to specify: exact arithmetic, rounding, ties, treatment of participants without a separate compile step, required evidence per metric and how ISA variants are weighted without multiplying one architecture's influence. Edition 1 is not a substitute for these decisions.

## Before implementation

The [local measurement trials](measurement-trials.md) support persistent same-language workers, not a qualified ranking. Verify repeated work and timing precision on controlled hardware, including variation across fresh JIT processes. Design reproducible provisioning for obscure toolchains without putting installation, network access or source compilation inside a runtime measurement. Only then migrate discovery, the CLI and the site's pinned data dependency together. No deployment or publishable ranking follows from local experiments.
