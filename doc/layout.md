# The tree is the index

```text
impl/
  c/
    language.json
    sum-u32/v1/
      strict.c
      idiomatic.c
      optimized.c
  python/
    language.json
    sum-u32/v1/
      idiomatic.py
spec/
  sum-u32/v1/
    kernel.json
    spec.md
```

Use stable [IDs and version numbers](plan.md). A version directory is `v` followed by its decimal number without leading zeros. Use ordinary UTF-8 files, not links. The path identifies each record. Don't copy IDs, version directories, lists of implementations or source paths into metadata.

## Add a language

Create `impl/<language>/language.json`. Follow the [C profile](../impl/c/language.json). Schema 2 has five fields: `schema` (integer `2`), `name`, `version`, `extension` (without the dot) and `facts`. The profile says nothing about kernels.

Key each answer by a shared [question ID](features.md). Include a typed `value` and primary HTTPS `evidence` URL. Omit unknown or inapplicable answers. A boolean `false` is a sourced negative, not missing data.

## Add a kernel or version

Write `spec/<kernel>/v<version>/spec.md` for the rules and `kernel.json` for the data. Follow [sum-u32 v1](../spec/sum-u32/v1/). Schema 2 contains `schema`, `name`, `kind` (`algorithm` or `task`), `categories` (distinct IDs), `summary`, `signature` and `workloads`. Each workload has a unique `id`, `input` and independent `expected` result. Document representations and the verification method in the spec. Changes that affect comparability require a new version.

`signature` describes one call, not a foreign ABI. The caller lends a contiguous, immutable `input` row for the duration of the call and receives an exact `result`. Any `output` is a separate, caller-owned mutable row valid for that call. The caller allocates, initializes and checks storage outside kernel timing. No submission may retain a row or allocate scratch space in these shapes.

| input | output | result | capacity | reset | fixture `expected` |
| --- | --- | --- | --- | --- | --- |
| `u32` | `none` | `u64` | `none` | `none` | scalar result |
| `u8` | `u8` | `u64` | `input-length` | `zero-before-batch` | retained bytes, whose length is the result |

The [byte filter](../spec/filter-nonzero-u8/v1/) also requires an unchanged output suffix. A new task still needs an independent oracle. Only a new call shape should require extending language support.

## Submit an implementation

Place one self-contained function in `impl/<language>/<kernel>/v<version>/<goal>.<extension>`. The version must already have a shared spec. The filename selects exactly one [goal](methodology.md): `strict`, `idiomatic` or `optimized`. Use the extension from the language profile. No entry point, harness, timing code or setup scripts. Missing files are gaps in coverage, not failures or zero scores.

Kernel files contain code only. Omit comments, documentation comments and docstrings in every language. The source explorer displays these files verbatim. Keep the contract in `spec.md` and describe dependencies, flags, delegated work and optimization choices in the [implementation notes](index.md#implementation-notes).
