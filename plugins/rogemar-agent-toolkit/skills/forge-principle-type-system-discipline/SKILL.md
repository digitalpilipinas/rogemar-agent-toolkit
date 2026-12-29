---
name: forge-principle-type-system-discipline
description: "Apply when designing types, reviewing a function signature, or writing code in any statically-typed language. Make illegal states unrepresentable, brand semantic primitives, parse external data at boundaries, refuse to lie to the compiler, exhaust variants, derive from authoritative schemas."
disable-model-invocation: true
license: MIT
---
# Type System Discipline

Read [the shared Forge runtime](../workflow-orchestrator/references/forge-runtime.md) before dispatch or a runtime action. This skill supplies the method. The active Forge entry selects the profile router.

Use the type checker to remove impossible states, mismatched primitives, and unhandled variants at compile time, in any typed language. Prefer defining errors and special cases out of existence over adding handlers. `forge-typescript-best-practices` gives TypeScript syntax.

- **Make illegal states unrepresentable.** Do not model state as a bag of optional fields where contradictions compile (`{ completed: boolean; completedAt?: Date }`). Either derive the boolean from one source, or model the variants as sum types (`{ kind: 'open' } | { kind: 'done'; at: Date }`).
- **Types are constructions.** Build a type from the values you want instead of checking a looser one: a non-empty list is a head plus a rest; a time range is a start plus a duration. Choose the shape that cannot build the illegal value and expose the interface callers need on top of it.
- **Brand semantic primitives** such as `UserId` and `OrderId` so they are not interchangeable. Validate once at creation, trust the type downstream.
- **External data is untyped until parsed** (RPC, JSON, IPC, CLI args, config files, environment variables, database rows). Have a parse function at every boundary; see the **boundary-discipline** principle skill.
- **Don't lie to the type system.** Casts, unsafe coercions, and assertion functions that bypass the compiler are crashes waiting to happen. Prove the fact (validate, narrow, refine the model) or accept that the cast is a hazard.
- **Exhaustive matching is the compiler's job.** Adding a variant without handling it must fail compilation (`never` binding in TypeScript, `match` without a catch-all in Rust, `-Wincomplete-patterns` in Haskell, sealed classes in Kotlin).
- **Derive types from authoritative schemas** (protobuf, OpenAPI, GraphQL, database migrations, design tokens) instead of hand-rolling a parallel type; see the **encode-lessons-in-structure** principle skill.
- **Strengthen a type only where partiality appears.** An assertion, null check, or "this should never happen" throw marks a type that is too weak: push the check into the type, then stop. Prefer total functions (`sum` takes a plain list; `head` demands a non-empty one). Extra precision costs reuse and ceremony.

Tests:

- Can you write a comment explaining when this combination of fields is valid? The type is too loose; split it into a sum type.
- Do two arguments share a primitive type but mean different things? Brand them.
- Where did this `any`, `as`, or `assertNotNull` come from? Trace it to the boundary and validate there.
- If a variant is added next month, will the compiler show where to add a case? If not, the match is not exhaustive.
- Does this type duplicate a shape another file owns? Derive instead.
- Are you strengthening this type to keep an operation total, or just to be more precise? If nothing would otherwise panic, keep the plain type.

Full text: [principle](../engineering-playbooks/references/principles/type-system-discipline.md).
