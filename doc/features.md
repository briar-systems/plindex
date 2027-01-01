# Language feature questions

Compare a **specific guarantee or facility**, not a keyword. Each row below defines the question behind a `feature` in `impl/<language>/language.json`. The profiles are the data. The tables are a reading guide, not a second inventory of languages or implementations.

Use the declared edition and name any narrower reference release, runtime, target or build mode in the note. Include a concrete example and link to the relevant primary source. A language reference explains a guarantee. An implementation manual can establish what that implementation does, not what every implementation must do.

- `native` means a language construct, built-in operation or guarantee. `standard-library` requires a standard facility. `third-party` names a specific external dependency.
- `partial` means the facility provides only part of the requested behavior. Say exactly what is missing. A workaround alone does not qualify. For example, passing a context pointer explicitly is not closure capture. `experimental` requires an unstable feature or preview mode. An ordinary platform prerequisite belongs in the note, not necessarily under `partial`.
- `unsupported` needs positive evidence of the limitation, not a failed search. An absent claim is **unknown**. Use `unknown` for an explicit unresolved question with a source explaining the uncertainty.
- These labels are not an ordering. Do not total the badges. A raw pointer, a borrow check and a garbage collector answer different questions. Missing features are not benchmark failures.

## Reference versions

- [C11](../impl/c/language.json) uses the public N1570 committee draft. Section numbers refer to that draft. Optional facilities are identified explicitly.
- [mach 8](../impl/mach/language.json) uses the 8.30.0 reference and standard library 11.20.0.
- [Python 3.13](../impl/python/language.json) distinguishes language behavior from CPython details such as list layout and reference counting.
- [Rust 2021](../impl/rust/language.json) is an edition, not a compiler version. These answers use Rust 1.85.0, including the [Cargo profile defaults](https://doc.rust-lang.org/1.85.0/cargo/reference/profiles.html#default-profiles).

Unless a question invites external options, compare the language and its standard facilities only. For example, `unsupported` for C11 hash maps means there is no standard hash map, not that C programs cannot use one.

## Values and types

| Feature | Question |
| --- | --- |
| `fixed-width-integers` | Can a program request exactly 32 bits of unsigned integer storage? Distinguish storage from expression arithmetic. |
| `arbitrary-precision-integers` | Can integer magnitude grow beyond any fixed machine width? State whether storage grows automatically. Include named external options. |
| `integer-overflow` | Is ordinary signed integer addition defined beyond the largest representable positive value? Give the actual outcome, including build modes. Do not substitute unsigned addition. |
| `static-type-checking` | Does the standard translation or execution model require type checks before execution, such as diagnosing incompatible operand types? Optional analyzers are not mandatory checks. |
| `local-type-inference` | Can a local binding acquire a static type from its initializer without spelling that type? Dynamic binding and explicit type queries do not count. |
| `generic-functions` | Can one function declare a type parameter used by its arguments and result? Distinguish static checking, erased annotations and dispatch among prewritten overloads. |
| `records` | Can a programmer define an aggregate with named fields? Describe value versus reference behavior on assignment. |
| `tagged-unions` | Can one declare a closed set of variants with different payloads and an associated discriminant? Distinguish manual tag conventions from enforced relationships. |
| `first-class-functions` | Can a callable be stored in a variable and passed to another function? A function pointer counts. Capture is a separate question. |
| `capturing-closures` | Can a function value carry bindings from its defining scope without an explicit context argument? State capture and lifetime rules. |

## Memory and safety

| Feature | Question |
| --- | --- |
| `array-bounds-checks` | Does ordinary variable indexing into a built-in fixed array or standard sequence reject an out-of-range index? Name the container and build modes. Raw pointers are separate. |
| `raw-pointers` | Can a program hold a typed address and directly dereference it? Name any unsafe boundary or library requirement. |
| `explicit-deallocation` | Can user code explicitly release an allocation before scope exit? Identify the allocation family. Dropping a binding is not enough. |
| `automatic-reclamation` | Does an object's ownership or reachability govern automatic reclamation of heap storage, without explicit release by the programmer? Explain the mechanism and any guarantees about timing or cycles. |
| `borrow-checking` | Does static checking reject a reference that outlives its referent in ordinary safe code? Distinguish lifetime checks from keeping an object alive at runtime. |
| `scope-cleanup` | Can user-defined cleanup be attached to leaving a lexical block, including early return? Explain what happens on exceptional exits. |

## Control flow and execution

| Feature | Question |
| --- | --- |
| `recoverable-errors` | How can a callee report a recoverable failure to its caller through a standard mechanism? Distinguish returned values, ambient state and nonlocal transfer. |
| `pattern-matching` | Can control flow select a structural pattern and bind its components? Equality tests alone do not count. |
| `compile-time-evaluation` | Can a user-defined function be evaluated as part of translation to initialize a required constant? Optimizer folding alone does not count. |
| `threads` | Can a program launch and join a thread in the same process? State any implementation, target or parallel execution limits. |
| `mutexes` | Can threads serialize access to shared state with a standard mutual exclusion primitive? Specify lock and release behavior. |
| `async-await` | Is there language syntax for suspending an asynchronous function while awaiting a result? Distinguish the scheduler from the syntax. |

## Libraries and integration

| Feature | Question |
| --- | --- |
| `dynamic-arrays` | Is there a resizable contiguous sequence with an append operation? Distinguish element storage from references and manual reallocation. |
| `hash-maps` | Is there a ready-to-use hash-based key-value container? Name key constraints and lookup behavior. An abstract mapping alone does not guarantee hashing. |
| `unicode-text` | Is there a facility for decoding UTF-8 to Unicode scalar values or code points? Give the invalid-input behavior and distinguish bytes from text. |
| `c-abi-calls` | Can code invoke an external function using the platform C calling convention? State any declaration, layout or safety obligations. |
| `unit-testing` | Does the language, its standard library or its official toolchain discover and run marked tests? A standalone assertion does not qualify. |

## Reading a comparison

For example, compare `array-bounds-checks` with `raw-pointers` and `scope-cleanup` with `automatic-reclamation`. A checked sequence need not make every pointer access safe. Releasing a lock on return need not imply automatic memory management. These distinctions matter when reading benchmark safety profiles.
