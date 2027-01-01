# The Programming Language Index

This repository is data and source only. The directory tree is the index. There is no registry to update and nothing to run here.

- [`impl/`](impl/) groups profiles and standalone functions by language: [C](impl/c/language.json), [mach](impl/mach/language.json), [Python](impl/python/language.json) and [Rust](impl/rust/language.json).
- [`spec/`](spec/) defines each versioned contract once, including its [correctness cases](spec/sum-u32/v1/kernel.json). These small inputs are not timing workloads.
- [`examples/plan.json`](examples/plan.json) selects the [strict C function](impl/c/sum-u32/v1/strict.c) for the `edge` case. It contains no commands or paths.

## Unsigned integer kernels

All three v1 kernels take a read-only array of `u32` values and return one exact `u64` number.

| Contract | Kind | Result |
| --- | --- | --- |
| [sum-u32](spec/sum-u32/v1/spec.md) | Task | Sum of all values |
| [count-nonzero-u32](spec/count-nonzero-u32/v1/spec.md) | Task | Number of nonzero elements |
| [linear-search-zero-u32](spec/linear-search-zero-u32/v1/spec.md) | Algorithm | First zero's index or the array length |

Compare the [strict](impl/rust/linear-search-zero-u32/v1/strict.rs), [idiomatic](impl/rust/linear-search-zero-u32/v1/idiomatic.rs) and [optimized](impl/rust/linear-search-zero-u32/v1/optimized.rs) Rust searches. All scan forward and stop at the first match.

## Contribute

Read the [layout](doc/layout.md), [comparison rules](doc/methodology.md) and [review process](doc/review.md). Add a profile for a new language or a single file for a new implementation. Leave missing goals absent. Propose changes to semantics or timing boundaries before writing code.

To check a checkout, use [plindex-runner](https://github.com/briar-systems/plindex-runner) beside it. From the runner directory with mach 8.30.0:

```sh
mach dep pull .
mach build .
mach run . -- discover ../plindex
mach run . -- plan ../plindex/examples/plan.json ../plindex
```

The runner reads local files, checks relationships and resolves the plan. It does not fetch citations, compile submissions or prove that a function is correct. See the [project guide](doc/index.md) for how we review evidence.
