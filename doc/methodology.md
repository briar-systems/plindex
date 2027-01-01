# Three independent implementation goals

Every kernel targets all three goals. A goal can lack submissions. Record a concrete reason for ineligibility when a language cannot satisfy the contract. That differs from missing code, incorrect output or an inconclusive measurement. Never weaken strict requirements to fill a table.

| Goal | Question | Constraints |
| --- | --- | --- |
| `strict` | What does the toolchain make of equivalent source methods? | Follow the reference algorithm, types, layout, ownership, allocation, initialization, iteration order, operations, helpers and boundaries. No hand SIMD or unrolling unless explicitly prescribed. Legal compiler optimization including auto-vectorization is welcome. |
| `idiomatic` | What would an experienced practitioner write first? | Prefer clear conventional code and standard facilities. Disclose delegation, including native standard library fast paths. No deliberate pessimization or tuning tricks. Ask a language specialist to review. |
| `optimized` | What is the fastest known conforming source? | Permit layout changes, intrinsics, manual SIMD, unsafe code, custom allocation, specialization and cache-aware transformations. Disclose each and use PGO only with published, independent training data. No outsourcing the kernel to another language. |

All goals keep the kernel identity, input, output, numerical semantics and timing boundary. No inline assembly, embedded machine code, precomputed answers, input recognition or skipping required work. A compiler intrinsic for one hardware operation is not an external implementation of a kernel. Verify edge cases and the actual measurement inputs outside timing. Correct output alone does not prove equivalent work.

## Comparing evidence

Start within the same specification, workload, goal, campaign, machine, clock profile, OS, target ISA policy, threads, safety, lifecycle and metric. Name the axis under investigation (for example compiler release) and hold everything else constant. Expose every mismatch when deliberately crossing boundaries. Never pool cold starts and steady state, or rank incompatible rows. Measure individual kernels before aggregates.

Publish sample distributions, units, counts, uncertainty, invalidations and reasons alongside summaries. Treat indistinguishable results as inconclusive, not a podium. An optimized-time / idiomatic-time ratio is a property of two submissions under matched conditions, not a language score. It may exceed one.
