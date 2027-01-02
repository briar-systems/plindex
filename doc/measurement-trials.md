# Measuring kernels without a shared ABI

**Local method trials, not rankings.** These results test a runner design. No submission, host, threshold or scoring rule was qualified by these runs. The [current methodology](methodology.md) still applies.

**Recommendation:** Use persistent workers for sustained throughput. Check that the compiled loop still does the requested work, then measure how small a difference the host can resolve. These are separate tests. Here a correct checksum hid hundreds of eliminated calls, matching clocks hid scheduling delays, and one JIT workload had two distinct speeds across launches despite nearly identical instruction counts.

## Proposed measurement boundary

1. Start a fresh worker written in the participant's language. Load the kernel as ordinary source, not an exported foreign function. The worker needs a program for its signature and ordinary byte I/O, not a platform timer, profiler or per-kernel harness. Keep affinity, scheduling diagnostics, limits, clocks and hardware counters in the supervisor.
2. Prepare deterministic input rows before `READY`. Record workload identity, seed, order, working set, reuse policy and expected results. Validate individual outputs outside timing. Use separate processes for conformance checks so they cannot accidentally warm a cold-start measurement.
3. Interleave rows and accumulate a separate result for each. After `READY`, time one round trip from sending `GO` to receiving `DONE`. Then request and verify the results outside timing. No per-call communication. Report elapsed time, count and amortized cost. Row selection, the loop, observable result consumption and the handoff remain in the measurement. Do not subtract an empty loop or call this isolated function latency.
4. Preserve launch and preparation, cold execution, warmup and sustained throughput as different observations. Warm up on the actual distribution. Pilot in complete input cycles, then freeze the count before collection. A target duration is for sizing work, not a deadline to check inside a kernel. Never silently use fewer hard cases for a slower runtime.
5. Use several fresh processes, balance execution order and keep every attempt. Batches from one process are repeated observations, not independent launches. Check stability within and across launches. An unstable result is inconclusive, not an invitation to select the fastest window. Run counter diagnostics separately from the primary elapsed-time pass.

## What we tested

Linux x86-64, Ryzen 7 5800X3D, busy host, no isolation or clock lock. Workers ran on logical CPU 6 except for the compiler experiment on CPU 2. mach 8.31.1 release, GCC 16.2.1 `-O3 -march=x86-64-v3`, LuaJIT 2.1.1795877850. The first comparison also used CPython 3.13.14. The native sum kernels were taken from `32aa9ad`. The Lua kernels were trial implementations using tables. They were not strict-layout submissions.

Unless noted, the workload summed 16 rotating runtime-generated rows of 5 or 4,096 elements. Matched trials used common seeds. The Lua sum trials bounded inputs and checked that the aggregate stayed exactly representable below 2⁵³. This does not establish full unsigned 64-bit conformance. The first timing trials verified one aggregate per batch and timed through receipt of that result. The compiler experiment and final prototype also tested per-row totals with separate result transfer. Neither approach verifies every individual return in a long batch. Cancelling errors are possible.

### Whole-process regression versus persistent batches

A fresh process ran each of `N`, `2N` and `3N` calls in balanced order. Fitting elapsed time with an intercept gave a slope of `(T₃ − T₁) / (2N)`. The slope was negative for 20 of 144 short trials and 4 of 72 trials with eight times the work. Correct results did not rescue the estimator. Do not use launch-to-exit regression as the primary kernel timer. Whole-program elapsed time remains useful as an independent metric.

Persistent workers allowed an internal reference clock around exactly the same batch loop. In the longer batches, median paired external overhead for five elements was 0.39% in mach, 0.49% in C and 0.017% in CPython. For 4,096 elements it was 1.87%, 1.75% and 0.037%. The counts differed by input size. A fixed invocation count is not a fixed measurement error budget.

### JIT compilation can resume after warmup

Compare the same LuaJIT executable with default settings and `-joff`. Use 12 independent VMs per mode and workload in each timing pass. The first pass had no internal clock or FFI. A separate pass used an internal reference clock. Each phase ran twelve 16-call probes, then eight long batches. External worker-only user cycles and instructions were collected together with no observed multiplexing. Separate `-jv` runs located compilation events without logging in the timing runs.

For linear search, the first 20 batches contained no zero. Before batch 21, replace only the final element in each row with zero. All 4,096 comparisons are still necessary. The new outcome compiled a side trace in batch 21 in all three diagnostic runs. The table compares the first 16 calls after the switch against the median duration or instruction count of probes 4 through 9 **after the same switch**, then takes the median ratio over VMs.

| Mode | Elapsed ratio | Retired instruction ratio |
| --- | ---: | ---: |
| JIT enabled | 1.714× | 1.0670× |
| `-joff` | 1.002× | 1.00002× |

This is evidence for warming the **workload**, not just the function. It does not prove that every timing spike is compilation. Even stable instructions can coexist with drifting elapsed time. Keep the cold observations. If the distribution changes, treat it as a distinct phase. Test mixed distributions explicitly rather than concatenating conveniently warmed results.

### Batch duration and supervisor placement

For each language and length, use 12 pairs of fresh workers. Alternate which supervisor placement runs first. Increase work geometrically to about 2 ms of process CPU time, then size from the median of three pilots. Use the first worker's estimate for both members of a pair. Round up to complete 16-row cycles. Each worker runs four balanced blocks of four durations. No hardware profiling in this pass.

The gap is `100 × (external − internal) / internal` for the same batch. Each entry summarizes 288 batches pooled across mach, C, LuaJIT and the two lengths. These are descriptive quantiles, not independent confidence intervals.

| Target worker CPU | Same logical CPU, median gap | Same CPU, p95 | Separate physical core, p95 |
| ---: | ---: | ---: | ---: |
| 1 ms | 1.158% | 61.602% | 154.190% |
| 5 ms | 0.234% | 0.367% | 18.387% |
| 20 ms | 0.072% | 0.139% | 5.448% |
| 50 ms | 0.032% | 0.056% | 2.170% |

**50 ms is a starting pilot target, not a universal minimum.** The same-CPU 50 ms p99 gap was still 1.61%. The supervisor was blocked during execution. Sharing a logical CPU with a sleeping supervisor helped on this busy host, not necessarily on an isolated one. Retest both placements on actual hardware. Do not infer tail behavior from the median cost of a zero-work exchange.

### Agreement between elapsed clocks is not qualification

In 281 of the 288 same-CPU 50 ms batches, the clocks agreed within 0.1%. In **126 of those 281**, elapsed time exceeded worker CPU time by more than 10% of elapsed time. A preemption inside the loop affects both clocks.

A separate run removed every internal timer, including the Lua FFI reference. The supervisor read Linux process CPU time and `/proc/<pid>/schedstat` outside the elapsed interval. There were 12 launches per language and length, with eight measured batches at a fixed count per launch. A deliberately strict diagnostic, set before the run, flagged a launch if any of these held:

- Any batch had `abs(1 − worker CPU / elapsed) > 1%`.
- Absolute change from the first four to last four median costs exceeded 2%.
- Median absolute deviation exceeded 1% of median elapsed cost.

It flagged **54 of 72 launches**. Of 576 measured batches, 200 crossed the CPU discrepancy threshold. All 186 with reported scheduler wait above 1% of elapsed time were among those 200. Clock boundaries differ, and these OS signals are related. The other 14 are not necessarily false positives. The p95 absolute error against the 50 ms CPU target was 44.8% in this run. A pilot cannot predict a machine that changes under load.

This diagnostic applies only to single-threaded, CPU-bound, nonblocking work. It is not valid for I/O or runtimes with additional active threads. Do not divide away descheduling or replace wall time with process CPU time. Even an uninterrupted thread can share execution units, caches or memory bandwidth. Passing this screen is not evidence that a host is qualified.

### Correct answers can hide eliminated work

For the native sum kernel we varied the loop around the call, the number of rows, the row length and whether the length was a compile-time constant. The supervisor collected grouped user instructions and cycles from the worker between `GO` and `DONE`, then fetched the results. All 5,500 batches validated, including 550 warmups. All 2,475 measured pairs had counters running for the full enabled interval.

These are median retired instructions across nine rounds with GCC, 4,096 elements per sum and a runtime length. The grouped and interleaved variants used the same 16 rows and returned a total per row.

| Requested work | 512 sums | 1,024 sums |
| --- | ---: | ---: |
| Same row, ordinary call | 2,631,281 | 5,262,450 |
| Same row, `noinline` | 5,222 | 5,222 |
| Grouped by row, `noinline` | 90,717 | 90,717 |
| Interleaved rows, `noinline` | 2,900,570 | 5,801,050 |
| Grouped by row, separate translation units without LTO | 2,899,219 | 5,798,163 |

In the second row GCC executed **one sum and a multiply**. In the third it did that once per distinct row. The disassembly shows `call` followed by `imul` in both cases. Inhibiting inlining did not prohibit reuse of the return value. Separate compilation is useful as a diagnostic, not a rule to impose on participants.

Even doubling the instructions is insufficient proof. With the same five-element row and literal length, Clang 23.1.7 went from 49,261 to 98,413 instructions. It summed once and then repeatedly added that result using vector instructions. mach repeated the reduction but moved the input loads and widening outside the loop. Inspect the **measured binary** for loads and computations relative to the loop backedge. For JITs, inspect the generated traces. Compare instruction growth across both invocation counts and input lengths.

Per-row totals still improve verification. A simulated swap of the first two totals preserved the grand total but was detectable in all 3,100 batches that returned multiple totals.

### The wrapper can change what wins

Changing only a rotating scalar accumulator to one accumulator per row changed median paired user cycles as follows. These are sensitivity measurements on an uncontrolled host, not precise costs or language comparisons.

| Build | 5 elements | 4,096 elements |
| --- | ---: | ---: |
| C (GCC) | +15.85% | +1.09% |
| C (Clang) | +0.75% | +0.75% |
| mach | +13.34% | +0.33% |

Even selecting a row with runtime modulo instead of a power-of-two mask changed GCC cycles by +19.16% for five elements and +0.12% for 4,096. Making the length five a compile-time constant instead of runtime data changed incremental instructions per request from 45 to 18 for GCC, 49 to 13.5 for Clang and 40 to 20 for mach.

Specify length visibility, row selection, order, working set and result handling as part of the workload. Keep wrapper-sensitive cases separate. Increasing the batch duration cannot amortize work done on *every* iteration. Do not subtract a lookup-only baseline. It compiles differently. Even the largest tested native pool, 256 rows of 4,096 words, fits in 4 MiB and therefore in this processor's 96 MiB L3. This was not a DRAM test.

### Can the method resolve a small difference?

For each language and length, run 12 pairs of fresh processes from the **same program**. Give both the same inputs and average their calibrated rates to choose a shared count. In the control both request the same number of calls. In the second comparison B requests exactly 5% more, still in complete 16-row cycles. Compare **total** elapsed time. Under linear scaling the expected change is 5%. This is not an injected 5% increase in per-call cost.

Run one worker at a time. Interleave the two comparisons, using both `ABBA` and `BAAB` for each. Compare the first adjacent A and B observations with the ratio of geometric means over four observations per arm. The latter uses more samples as well as balancing order. Each row summarizes 72 pairs across six workloads. Error is absolute deviation from the nominal change, in percentage points (pp).

| Elapsed comparison | Median change | Median error | p90 error | Within 2 pp | B took longer |
| --- | ---: | ---: | ---: | ---: | ---: |
| Adjacent, equal work | +0.05% | 2.00 pp | 13.59 pp | 36/72 | 37/72 |
| Balanced, equal work | +0.22% | 1.96 pp | 8.25 pp | 37/72 | 38/72 |
| Adjacent, 5% more calls | +4.64% | 2.10 pp | 11.60 pp | 34/72 | 61/72 |
| Balanced, 5% more calls | +4.53% | 1.39 pp | 8.08 pp | 42/72 | 65/72 |

The balanced comparison got the direction right in 65 of 72 perturbed pairs. Yet **35 of 72 equal-work pairs differed by more than 2%**. These are observed discrepancies, not tests of statistical significance. Using worker CPU instead reduced median absolute errors to 0.73 and 0.88 pp respectively, but answers a different question.

Pooling hides workload differences. For each workload, order the 12 balanced elapsed changes and examine the third through tenth values. All six equal-work ranges included zero. With extra work, five excluded zero. For LuaJIT at 4,096 elements the range was −0.97% to +5.91%, compared with −13.83% to +6.81% for equal work. The measurements do not establish why. These are descriptive ranges, not confidence claims on a shared host.

### Combined prototype

The final worker used only standard library byte I/O and an ordinary same-language kernel call. The mach worker used `std.system.os` without any platform branches. We built that single source for Linux, Windows and Darwin, each on x86-64 and Arm64. **Only Linux x86-64 ran.** The experimental supervisor used Linux scheduling APIs. Cross-compilation does not test binary pipe behavior or the supervisor on other systems.

```text
supervisor                                      worker
length + 16 input rows  ----------------------> prepare once per process
count                   ----------------------> clear per-row totals
                        <---------------------- READY
start timer, GO         ----------------------> interleave rows, update totals
stop timer              <---------------------- DONE
FETCH                   ----------------------> encode results
check each total        <---------------------- 16 × u64
```

The first twelve batches in each process requested just one call per row, so every return could be checked. Longer batches checked a total per row. We confirmed that the native release binaries still loaded inputs inside the repetition loop before `DONE`. In 144 fresh workers we verified all 70,384 row totals across 4,399 batches, including 1,152 measured batches. Swapping the first two totals during a negative replay correctly failed verification.

Repeating the balanced test with this protocol and fresh inputs yielded a median change of +0.08% for equal work and +5.07% for 5% more calls. The latter took longer in 67 of 72 pairs. **21 of 72 equal-work pairs still differed by more than 2%**, and the 90th percentile absolute error was 9.98 percentage points. Load changed between experiments and cross-builds ran during part of this trial. Do not attribute differences between trials to the protocol change.

### A stable process can still be unrepresentative

Two LuaJIT pairs in the combined trial differed by about 46% in mean worker CPU time per request for the 4,096-element sum. To investigate, we held **the entire input constant** across 48 new VMs, using one of those pairs' seeds. Each ran twelve 16-call warmup batches followed by eight batches of 8,192 calls. We measured worker user cycles and retired instructions together, without trace logging. The counters ran for the entire enabled interval.

The median instructions per element for each VM ranged from 6.036896 to 6.036909. Yet median cycles per element fell into two distinct groups:

| Fresh VMs | Range of VM medians | Median within group |
| ---: | ---: | ---: |
| 14 | 3.046–3.080 cycles | 3.064 cycles |
| 34 | 4.482–4.739 cycles | 4.645 cycles |

For a separate diagnostic, we interleaved 24 VMs with LuaJIT machine-code logging enabled. Their inner sum loops had the same six instructions after normalizing addresses. When the loop began at byte offset 48 modulo 64, it crossed a 64-byte boundary and the VM was in the higher-cycle group. At offsets 0 and 16 it was in the lower-cycle group.

Before running another 36 logged VMs we recorded a prediction: above 4 cycles per element for offset 48, below 4 for offsets 0 and 16, otherwise unclassified. It matched **36/36**: 25 high and 11 low. No other offsets occurred. This is an association on one CPU with one JIT build. We did not independently control alignment or establish the cause of the original outliers. Logging can itself change code layout.

A longer warmup in a single VM cannot sample variation between launches. Keep the launch-level distribution, flag distinct groups and show trace evidence separately. Do not discard a slower group as noise or select the best code layout.

## Before ranking anything

1. Verify correctness separately from timing. Freeze the workload and wrapper, audit actual generated code and check counter scaling. Include a matched control when the wrapper may dominate. Verify that work is complete before `DONE`, including synchronization for asynchronous implementations.
2. Reserve a physical core, control its SMT sibling and measure sustained clock and thermal behavior. Repeat placement and calibration checks on each candidate host. Use elapsed time as the primary observation, CPU time and counters as diagnostics.
3. Establish a resolution for each workload and environment using equal-work controls and known perturbations. Specify the comparison, sample budget, timeout, stability criteria and treatment of ties before collecting a campaign. Retain all attempts. Report inconclusive results when the campaign fails, rather than trimming until it passes. None of the thresholds above is publication policy.

## Trial records

The local archive at `~/.local/share/plindex/experiments/` contains README files, sources, build instructions, raw samples, analyses and checksum manifests. In report order: `initial-01`, `jit-01`, `batch-01`, `qualify-01`, `work-01`, `pairs-01`, `protocol-01` and `jit-02` (including `holdout/`). These are private working files on the experiment host, **not public evidence**. A published [PLI snapshot](direction.md) must include independently accessible artifacts.
