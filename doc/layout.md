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

Create `impl/<language>/language.json`. Follow the [C profile](../impl/c/language.json). Schema 1 has five fields: `schema` (integer `1`), `name`, `version` (the language edition, not a compiler build), `extension` (without the dot), and `claims`. The profile says nothing about kernels.

Give each claim a unique `feature` ID, `support` level, explanatory `note` and primary HTTPS `evidence` URL. Use the same ID for the same question across languages. For example, `fixed-width-integers` asks about exact-width storage, not whether arithmetic can grow beyond a fixed width. Record exceptions and platform limits. A missing claim means unknown. See [language evidence](catalog.md).

## Add a kernel or version

Write `spec/<kernel>/v<version>/spec.md` for the rules and `kernel.json` for the data. Follow [sum-u32 v1](../spec/sum-u32/v1/). Schema 1 contains `schema`, `name`, `kind` (`algorithm` or `task`), `categories` (distinct IDs), `summary` and `workloads`. Each workload has a unique `id`, `input` and independent `expected` result. Document representations and the verification method in the spec. Changes that affect comparability require a new version.

## Submit an implementation

Place one self-contained function in `impl/<language>/<kernel>/v<version>/<goal>.<extension>`. The version must already have a shared spec. The filename selects exactly one [goal](methodology.md): `strict`, `idiomatic` or `optimized`. Use the extension from the language profile. No entry point, harness, timing code or setup scripts. Missing files are gaps in coverage, not failures or zero scores.

Kernel files contain code only. Omit comments, documentation comments and docstrings in every language. The source explorer displays these files verbatim. Keep the contract in `spec.md` and describe dependencies, flags, delegated work and optimization choices in the [implementation notes](index.md#implementation-notes).
