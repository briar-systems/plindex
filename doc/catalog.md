# What a row means

Language, dialect/version, compiler or runtime, release and build configuration are independent. Never attribute one compiler's result to a whole language. [Feature definitions](features.md) ask precise questions: fixed-width integers are not the same as arbitrary precision, and bounds checks by default differ from optional ones. Record support per version with authoritative references, a small example and caveats (platform, flags, implementation, maturity). Model native, standard library, third-party, partial, experimental, unsupported and unknown explicitly. No entry means unknown. Negative claims need evidence too.

## Kernels

A kernel has a stable ID, specification version, kind, categories and overlapping tags. The kind says what cannot change:

- **Algorithm**: preserve the named algorithm in every goal. A merge sort cannot be replaced with radix sort. Specify which variations still count.
- **Task**: preserve the outcome and boundaries. A sort-u32 task can allow either algorithm. JSON validation, tokenization and construction of a complete document are different tasks.

Define input and output representations, valid ranges, error behavior, tolerance and rounding, required work, timing boundaries, strict pseudocode and independent verification. Changes affecting comparability get a new specification version. Source revisions do not silently rewrite the definition.

A workload selects input type, dimensions, distribution, seed or fixed data and expected result. Use multiple sizes across cache boundaries. For sorting, cover random, ordered, reversed, nearly ordered, duplicate-heavy and identical inputs. For parsers, vary depth, content, encoding, size and validity. Publish generators, seeds, dataset digests, licenses and oracles. Keep tuning and evaluation data separate.

## Coverage roadmap

Start with reductions, searching, sorting, integer, floating-point and bit operations. Expand into SIMD, linear algebra, numerical methods, graphs, data structures, memory access and allocation. Include text, Unicode, parsing, serialization, compression, image processing, simulation, physics and rendering. Concurrency, I/O, networking, dispatch, generic code, exceptions and complete applications need explicit boundaries too. An application is a workload, not a fourth goal.
