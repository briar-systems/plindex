# The Programming Language Index

PLI is a reference for investigating languages. Every rank must be traceable to individual measurements. A claim should survive inspection without access to plindex.dev. This repository owns the public facts, input definitions, contracts, sources and rules. [The runner](https://github.com/briar-systems/plindex-runner) owns the measurement protocol. The website reads published snapshots. It never chooses the winners.

- [Design decisions for the combined index and runner](direction.md) (planned, not yet implemented)
- [Measurement trials: native workers, JITs and timing precision](measurement-trials.md)
- [Directory layout and contributions](layout.md)
- [Language evidence and kernel identity](catalog.md)
- [Typed language facts](features.md)
- [Implementation goals and comparison rules](methodology.md)
- [Metric scores, profiles and ranking eligibility](scoring.md)
- [Review and corrections](review.md)
- [Planning interchange](plan.md)

## Reading the u32 examples

The [layout](layout.md) shows a subset of the tree. Each of the [three v1 kernels](../README.md#unsigned-integer-kernels) has one shared `spec/<kernel>/v1/` directory. The `input` in each `kernel.json` workload is a JSON array of u32 values. `expected` is a single JSON integer in the u64 range. These are correctness cases, not representative datasets or timing results.

To find a function, replace the hyphens in the kernel ID with underscores. For example, the files under `impl/<language>/count-nonzero-u32/v1/` each define `count_nonzero_u32`. Select one goal at a time. The interfaces are native to each language, not a shared binary ABI:

| Language | Example signature |
| --- | --- |
| C | `uint64_t count_nonzero_u32(const uint32_t *values, size_t n)` |
| mach | `pub fun count_nonzero_u32(values: *u32, n: u64) u64` |
| Python | `def count_nonzero_u32(values: list[int]) -> int` |
| Rust | `pub fn count_nonzero_u32(values: &[u32]) -> u64` |

The input is borrowed and read only. `n` counts elements, not bytes. C and mach accept a null pointer only when `n` is zero. The strict C functions require 64-bit `size_t`. Rust files are ordinary edition 2021 modules with no FFI. Python covers the idiomatic goal only.

## Implementation notes

The idiomatic Python sum uses `sum`. The nonzero count subtracts `list.count(0)` from the length. Both operations may run in native runtime code. The Python search uses `enumerate` and returns on the first match.

The optimized C, mach and Rust reductions use four independent accumulators. Partial sums cannot exceed the final sum because the inputs are unsigned. The combined count fits in a u32 because the contract limits the array length to 2³² − 1. The optimized searches test four consecutive elements per loop and return as soon as a test finds zero.

[filter-nonzero-u8](../spec/filter-nonzero-u8/v1/spec.md) adds a separate mutable output row. All three optimized functions handle four bytes at a time, emit retained bytes in order and finish with a scalar tail. None changes the suffix beyond the returned length.

## Measurement readiness

Next come more languages, independent verification, real dataset generators and frozen toolchain recipes. Only after runner qualification should we accept measurements. All measurement code, inputs, build recipes, environments, raw samples, analysis and evidence must be accessible without the website.
