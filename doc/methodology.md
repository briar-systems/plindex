# Three independent implementation goals

Every kernel targets all three goals. A goal can lack submissions. Record a concrete reason for ineligibility when a language cannot satisfy the contract. That differs from missing code, incorrect output or an inconclusive measurement. Never weaken strict requirements to fill a table.

| Goal | Question | Constraints |
| --- | --- | --- |
| `strict` | What does the toolchain make of equivalent source methods? | Follow the reference algorithm, types, layout, ownership, allocation, initialization, iteration order, operations, helpers and boundaries. No hand SIMD or unrolling unless explicitly prescribed. Legal compiler optimization including auto-vectorization is welcome. |
| `idiomatic` | What would an experienced practitioner write first? | Prefer clear conventional code and standard facilities. Disclose delegation, including native standard library fast paths. No deliberate pessimization or tuning tricks. Ask a language specialist to review. |
| `optimized` | What is the fastest known conforming source? | Permit layout changes, intrinsics, manual SIMD, unsafe code, custom allocation, specialization and cache-aware transformations. Disclose each and use PGO only with published, independent training data. No outsourcing the kernel to another language. |

All goals keep the kernel identity, input, output, numerical semantics and timing boundary. No inline assembly, embedded machine code, precomputed answers, input recognition or skipping required work. A compiler intrinsic for one hardware operation is not an external implementation of a kernel. Verify edge cases and the actual measurement inputs outside timing. Correct output alone does not prove equivalent work.

## How is the implementation called?

Execution context is independent of the three goals. An optimized function can be called across a library boundary. A strict function can be inlined. Never infer one axis from the other.

| Context | Measurement | Required evidence |
| --- | --- | --- |
| `native` (default) | Warm batch called from the same language using its ordinary conventions. Allow inlining and specialization. | Native worker and linked batch loop, including any remaining callees. |
| `isolated` | Same workload with a distinct non-inlined function in the language's own convention. | Build constraint and actual call site. Omit the result if the boundary cannot be enforced. |
| `interop` | Warm batch called by a common client through a specified external ABI. | Client, adapters and exported entry points. Include conversion costs inside the boundary. |
| `end-to-end` | One program invocation from launch through exit, including startup, decoding, work and output. | Process and I/O contract. Check output after timing. This is not a kernel time. |

The versioned spec defines the operation. A measured batch also includes its loop, argument handling and result stores. Report the total, count and setup policy. Dividing a batch by its count yields amortized cost, not isolated call latency. Never subtract an empty call to estimate a different context.

Provide the same runtime inputs in the same order to all competitors. Specify batch reuse, working set and search hit positions. Check every result against an independent reference. Repeating one pure call on identical input can legally collapse an entire batch to a single calculation. Inspect the measured binary, not a separately rebuilt function, for eliminated or moved work. Publish any optimization barriers. An assembly listing alone does not prove a path executed.

Collect hardware events in separate passes. Record the exact event, hardware, privilege filters, measurement scope, enabled and running time where available, and any multiplexing. Derive ratios such as instructions per cycle only from compatible simultaneous counts. A denied, unavailable or unscheduled event is missing, not zero. Never combine whole-process events with kernel-only time to infer a clock rate.

## Comparing evidence

Start within the same specification, workload, goal, execution context, campaign, machine, clock profile, OS, target ISA policy, threads, safety, lifecycle and metric. Name the axis under investigation (for example compiler release) and hold everything else constant. Expose every mismatch when deliberately crossing boundaries. Never pool cold starts and steady state, or rank incompatible rows. Measure individual kernels before aggregates.

Publish sample distributions, units, counts, uncertainty, invalidations and reasons alongside summaries. Treat indistinguishable results as inconclusive, not a podium. An optimized-time / idiomatic-time ratio is a property of two submissions under matched conditions, not a language score. It may exceed one.
