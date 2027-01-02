# Language facts

Each `impl/<language>/language.json` uses `schema: 2` and identifies the language by `name`, `version` and `extension`. Validate its `facts` object against [the shared questions](facts.schema.json), not the whole record.

Each optional question has a lowercase snake_case ID. Answer with exactly `value` and `evidence`. Use the declared boolean, bounded integer or enum string and an HTTPS link to the rule or implementation. Link to a section or PDF page when possible.

Use the question’s baseline and scope. Compare standard facilities unless the question names an external option. An implementation detail is not a language guarantee. Omit unknown or inapplicable answers. Use `false` or zero only when supported by evidence.

Compare answers to the same question, not totals across unrelated features.
