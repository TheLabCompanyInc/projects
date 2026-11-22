# Formal verification projects: student guide

As of 2026-11-21

Five project specifications for teams of three students, each 12 weeks on a laptop. Each project works in a growing open-source area of formal methods: proof assistants, model checkers and program verifiers, and how large language models write and check formal artifacts. Each has two tracks: an open-source track that lands fixes upstream, and a self-contained track that needs no upstream merge. Each is measured against a public benchmark.

## The problem worth solving

More code is written by AI models, and more systems need guarantees that tests cannot give. Formal methods state precisely what a system must do and check it by machine.

- **Proof assistants and AI.** LLMs now write Lean statements and proofs, and the open question is whether those statements say what the source says (project 1).
- **Rules as code.** Tax and benefit rules are being turned into executable code, and each translation needs checking against the law (project 2).
- **Distributed protocols.** Storage and coordination systems are specified and model-checked before they are built, and the checker itself must be sound and fast (project 3).
- **Verified Rust.** The standard library's unsafe code is being verified with bounded model checking, and new Rust systems are proved correct with deductive verifiers (projects 4 and 5).

## Projects

1. [LLM-assisted formalization in Lean 4](01-lean-formalization.md) · Intermediate · Track A: formal-conjectures · miniF2F, PutnamBench
2. [Autoformalizing tax rules with Catala](02-catala-tax-rules.md) · Intermediate · Track A: Catala (small; Track B is the main track) · SARA
3. [Model checking distributed protocols with TLA+](03-tlaplus-model-checking.md) · Beginner to intermediate · Track A: tlaplus and tlaplus/Examples · Examples manifests, SysMoBench
4. [Verifying Rust's standard library with Kani](04-kani-rust-std.md) · Intermediate · Track A: verify-rust-std and Kani · verify-rust-std challenges, SV-COMP
5. [Proving Rust code correct with Verus](05-verus-proofs.md) · Advanced · Track A: Verus · Verus-Bench, VeruSAGE-Bench, DafnyBench

Each project file lists what students learn, both tracks, a timeline, the benchmark, companies hiring in the US and India, job-listing counts and the hiring trend.

## Getting started

1. **Pick issues in week 1.** Example issues in each project were open and unassigned on 2026-11-21. They are examples; choose current ones with the maintainers.
2. **Check each project's contribution rules.** Some need a CLA (formal-conjectures) or a DCO sign-off (TLA+), some ask for AI use to be disclosed, and none allows AI tools as co-authors.
3. **Talk to maintainers first.** Comment on the issue before writing code, so a maintainer expects the pull request.

## How hiring managers will judge the work

- **Bring:** merged pull requests with your names, results with the exact command and budget to reproduce them, and one bug or misformalization you found and how you showed it was wrong.
- **Prepare to explain:** what your proof or model check does and does not guarantee, and how you would know if a specification were vacuous.
