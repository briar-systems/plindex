# Plan v1

A plan describes one dry-run selection, not a build recipe or proof of eligibility. The caller supplies it separately from the index. It is a flat JSON object with exactly these fields, each once. No commands or paths. The runner checks the planning profile and resolves the workload and source in the same checkout. A missing goal or a mismatched kernel version invalidates the plan.

| Field | Value |
| --- | --- |
| `schema` | integer `1` |
| `kernel`, `workload`, `language` | stable IDs, 1 to 64 lowercase ASCII letters, digits or hyphens, starting with a letter |
| `version` | kernel specification integer from 1 to 2147483647 |
| `goal` | `strict`, `idiomatic` or `optimized` |
| `target` | `linux-x86_64` |
| `isa` | `x86-64-v1`, `x86-64-v2`, `x86-64-v3`, `x86-64-v4` or `native` |
| `threads` | integer `1` in this prototype |

A frozen executable campaign will additionally need exact catalog, source, runner and input identities, compiler/runtime versions and flags, safety and lifecycle settings, host qualification and sampling policy. Never turn a v1 plan directly into a command.
