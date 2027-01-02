# The Programming Language Index

This repository is data and source only. The directory tree is the index. There is no registry to update and nothing to run here.

- [`impl/`](impl/) groups profiles and standalone functions by language: [C](impl/c/language.json), [mach](impl/mach/language.json), [Python](impl/python/language.json) and [Rust](impl/rust/language.json).
- [`spec/`](spec/) defines each versioned contract once, including its [correctness cases](spec/sum-u32/v1/kernel.json). These small inputs are not timing workloads.

Compare [language features](doc/features.md) across all four profiles. Each answer is a boolean, a count or a choice from a fixed list, with a primary source. Missing answers are not negatives. The runner also counts coverage, lines and bytes directly from the submitted files.

## Unsigned integer kernels

These three v1 kernels take a read-only array of `u32` values and return one exact `u64` number.

| Contract | Kind | Result |
| --- | --- | --- |
| [sum-u32](spec/sum-u32/v1/spec.md) | Task | Sum of all values |
| [count-nonzero-u32](spec/count-nonzero-u32/v1/spec.md) | Task | Number of nonzero elements |
| [linear-search-zero-u32](spec/linear-search-zero-u32/v1/spec.md) | Algorithm | First zero's index or the array length |

Compare the [strict](impl/rust/linear-search-zero-u32/v1/strict.rs), [idiomatic](impl/rust/linear-search-zero-u32/v1/idiomatic.rs) and [optimized](impl/rust/linear-search-zero-u32/v1/optimized.rs) Rust searches. All scan forward and stop at the first match.

## Caller-owned output

[filter-nonzero-u8](spec/filter-nonzero-u8/v1/spec.md) writes nonzero bytes in order and returns the length. The caller provides the output space. A correct count with the wrong bytes fails verification. Compare the strict functions in [C](impl/c/filter-nonzero-u8/v1/strict.c), [mach](impl/mach/filter-nonzero-u8/v1/strict.mach) and [Rust](impl/rust/filter-nonzero-u8/v1/strict.rs).

## Contribute

Read the [layout](doc/layout.md), [comparison rules](doc/methodology.md) and [review process](doc/review.md). Add a profile for a new language or a single file for a new implementation. Leave missing goals absent. Propose changes to semantics or timing boundaries before writing code.

To check a checkout, use [plindex-runner](https://github.com/briar-systems/plindex-runner) beside it. From the runner directory with mach 8.30.0:

```sh
mach dep pull .
mach build .
mach run . -- discover ../plindex
mach run . -- facts ../plindex
```

Discovery reads local files and checks relationships. It does not fetch citations, compile submissions or prove that a function is correct. Supply a separate [plan](doc/plan.md) to the runner to select a workload and source. See the [project guide](doc/index.md) for how we review evidence.
