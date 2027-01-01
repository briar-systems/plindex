# The Programming Language Index

PLI is a reference for investigating languages, not a single score. A claim should survive inspection without access to plindex.dev. This repository owns the public facts, input definitions, contracts, sources and rules. [The runner](https://github.com/briar-systems/plindex-runner) owns the measurement protocol. The website reads published snapshots. It never chooses the winners.

- [Directory layout and contributions](layout.md)
- [Language evidence and kernel identity](catalog.md)
- [Implementation goals and comparison rules](methodology.md)
- [Review and corrections](review.md)
- [Planning interchange](plan.md)

Start with one exact integer reduction and tiny correctness vectors. These are examples, not representative datasets or timing results. Next come more languages, independent verification, real dataset generators and frozen toolchain recipes. Only after runner qualification should we accept measurements. All measurement code, inputs, build recipes, environments, raw samples, analysis and evidence must be accessible without the website.
