# The Programming Language Index

[The catalog](catalog.json) pairs versioned language claims with their evidence and collects implementations of specified tasks. Start with [sum-u32 v1](kernels/sum-u32/v1/spec.md) to compare three C loops and Python's built-in `sum`. The tiny vectors check correctness, not performance.

## Quickstart

From the repository root with Python 3 and only its standard library:

```sh
python3 -B validate.py
python3 -B -m unittest
```

The validator checks the catalog, local file references, evidence URL format, fixture arithmetic and [example plan](examples/plan.json). It does not fetch links, build or run submissions, or prove that the code is correct. The [plan](doc/plan.md) selects the strict C implementation for `edge`. It is not a build recipe.

## Contributing

- Read the [project guide](doc/index.md) and [review rules](doc/review.md). Propose changes to semantics or boundaries before writing code. Give incompatible specifications a new version.
- Use [stable IDs](doc/plan.md). For each [claim](doc/catalog.md), cite a versioned source and give an example and limitations. `fixed-width-integers` asks about exact-width storage. `arbitrary-precision-integers` asks whether integer arithmetic can grow beyond a fixed width without external packages.
- Include fixed inputs and independent expected results. Link one standalone source per language and [goal](doc/methodology.md). Describe dependencies, flags, delegation and transformations in the spec. Keep each example under 1 KB.
- Run both checks above. Treat submissions as untrusted and reserve execution for isolated review.
