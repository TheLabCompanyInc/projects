# Proving Rust code correct with Verus: specifications, proofs and LLM proof repair

**12 weeks · laptop (plus an LLM API budget or one GPU for Track B).** Testing checks a program on some inputs. Deductive verification proves it correct on every input. The programmer writes a specification: preconditions, postconditions and loop invariants. They also write proof steps the tool cannot find alone. An SMT solver then checks that the code meets the specification. This differs from bounded model checking with tools like Kani, which explores executions only up to a fixed bound. Verus is the open-source verifier for Rust that works this way. Specifications and proofs are written in Rust syntax and erased before compilation, so the verified program runs at full speed. Dafny is the most widely used older language of the same kind, and it serves as a companion for comparison. The hard, human part is writing the proof annotations, which is why LLMs that write or repair them are now an active research area. Work on Verus itself, or build an LLM loop that repairs failing proofs and score it on public benchmarks. Two tracks: an open-source track in Verus and a self-contained track that needs no upstream merge.

**Difficulty: Advanced**

**Skills to start:** Rust (ownership, borrowing, traits), discrete mathematics and logic (induction, quantifiers, invariants), data structures and algorithms, Python scripting.

**Why it is worth solving.** Verified Rust is moving from research into production systems. AWS posts roles that ask for Verus experience: its Automated Reasoning Group lists "Lean, Verus, Dafny, Isabelle, or Rocq" ([posting](https://www.amazon.jobs/en/jobs/10593664/applied-scientist-automated-reasoning-group)), and Amazon Cryptographic Libraries asks for a theorem prover including Verus ([posting](https://www.amazon.jobs/en/jobs/10524924/applied-scientist-amazon-cryptographic-libraries)). Microsoft's team that moves C and C++ codebases to Rust backs each migration with "formal verification (such as Verus proofs)" ([posting](https://apply.careers.microsoft.com/careers/job/1970393557045291)). Systems built with Verus include Anvil, verified Kubernetes controllers ([OSDI 2024](https://www.usenix.org/conference/osdi24/presentation/sun-xudong)), VeriSMo, a security module for confidential VMs ([OSDI 2024](https://www.usenix.org/conference/osdi24/presentation/zhou)), and the Asterinas kernel's verified core ([vostd](https://github.com/asterinas/vostd)). On the Dafny side, the [AWS Encryption SDK](https://github.com/aws/aws-encryption-sdk) is written in Dafny. The AI angle is direct: LLMs now write much of the world's new code, and a machine-checked proof is a way to trust it without reading every line. Microsoft's VeruSAGE agent proves 797 of 849 tasks drawn from real verified systems with Claude Opus 4.5 ([leaderboard](https://microsoft.github.io/verus-proof-synthesis/)). Anthropic's code RL team asks for experience with "verifiers" and "formal methods" ([posting](https://job-boards.greenhouse.io/anthropic/jobs/5254364008)). The hard parts are:
- Keeping proofs fast and stable: quantifiers and triggers can make the solver slow or flaky across machines.
- Keeping the verifier sound: a bug in Verus can let a false claim "verify". Several open issues show exactly this (`ensures false` proved).
- Stopping an LLM from cheating: weakening the specification, adding `assume`, or marking code as trusted makes a proof pass without proving anything.

**What students learn (technical)**

- Specifications as contracts: `requires`, `ensures`, loop invariants and termination measures (`decreases`) ([guide: loops and invariants](https://verus-lang.github.io/verus/guide/while.html); [recursion and fuel](https://verus-lang.github.io/verus/guide/recursion.html))
- Ghost code: specification, proof and executable modes, and why proof code is erased from the compiled program ([guide: modes](https://verus-lang.github.io/verus/guide/modes.html))
- SMT-based verification: how proof obligations become solver queries, what is decidable, and where automation fails (nonlinear arithmetic, bit vectors) ([guide](https://verus-lang.github.io/verus/guide/smt_failures.html); [Z3](https://github.com/Z3Prover/z3))
- Quantifiers and triggers: matching loops, and profiling slow proofs ([guide: triggers](https://verus-lang.github.io/verus/guide/forall.html); [quantifier profiling](https://verus-lang.github.io/verus/guide/profiling.html))
- Trusted computing base and soundness: `assume`, trusted (`external_body`) specifications, and how a verifier bug breaks every proof built on it ([guide: assert and assume](https://verus-lang.github.io/verus/guide/assert_assume.html))
- Specification libraries: sequences, sets and maps as mathematical models of Rust collections ([vstd](https://verus-lang.github.io/verus/verusdoc/vstd/))
- LLM proof search: generate, check, repair from verifier errors, and how to measure it fairly under a fixed budget ([guide: LLMs for proofs](https://verus-lang.github.io/verus/guide/llmforverusproof.html); [AutoVerus](https://arxiv.org/abs/2409.13082); [AlphaVerus](https://arxiv.org/abs/2412.06176))
- The same ideas in a second language: Dafny's specifications, lemmas and hints ([Dafny reference](https://dafny.org/latest/DafnyRef/DafnyRef))

**Track A: open source (Verus)**

- *Work area, not a fixed issue list.* Verus is growing. Issues and pull requests not written by bots went from 332 (May–Jul 2026) to 665 (Aug–Oct), with 183 more in November 1–21. Issues alone went from 63 to 187. On 2026-11-21, 145 of 227 open issues had no assignee and no linked open pull request. New issues arrived at 28–29 a month in August and September, 130 in October (three people filed 75 of them) and 52 in November 1–21.
- *Who reviews.* Most work comes from collaborators. Verus merged 81 pull requests from 30 authors without collaborator status in Aug–Oct, so outside work does get reviewed. The [contributing guide](https://github.com/verus-lang/verus/blob/main/CONTRIBUTING.md) promises at least one review from a core contributor.
- *Contribution rules.* There is no CLA (MIT licence). Opinionated changes, such as new features or architecture changes, should start as a [GitHub Discussion](https://github.com/verus-lang/verus/discussions). Code must pass `rustfmt` and `verusfmt`. AI use is allowed, but agentic AI code must be disclosed with an `Assisted-by:` line, AI tools may not be listed as co-authors, and the pull request description and discussion comments must be human-written. Maintainers will close pull requests that overload reviewers.
- *Claiming issues.* There is no self-assignment, so comment on the issue in week 1 with your plan. Reproduce bugs with `--record` and shrink them with the [minimizers](https://github.com/verus-lang/verus/blob/main/source/tools/minimizers/README.md) before changing code.
- *Example open, unassigned issues (2026-11-21):* [#3578 internal error: unsupported type for decreases `&[u8]`](https://github.com/verus-lang/verus/issues/3578) · [#3477 Verus panics when the solver exits or rejects an option, instead of reporting an error](https://github.com/verus-lang/verus/issues/3477) · [#3331 `air::printer::clean_up_lines` panics when indentation is empty](https://github.com/verus-lang/verus/issues/3331) · [#2761 no specification for `OrdSpec::cmp_spec` for `int`](https://github.com/verus-lang/verus/issues/2761) · [#2657 precondition fails when using half-open slice ranges](https://github.com/verus-lang/verus/issues/2657)
- *Not an alternate:* Dafny merged only 3 pull requests from outside authors in Aug–Oct 2026, so use it in Track B rather than for upstream work.
- *Work:* take two or three issues to merged pull requests. Start with robustness bugs (panics and internal errors such as #3578, #3477 and #3331) and missing library specifications (#2761). Every fix needs a regression test in Verus's test suite that fails before the change. Teams that finish early can study an open soundness issue, such as one that proves `ensures false`, and propose a fix in the issue thread.
- *Deliverables:* merged fixes with regression tests; any new or corrected `vstd` specifications with proofs.

**Track B: self-contained**

- Build an LLM proof-repair loop:
  - Input: a Verus (or Dafny) program whose specification is fixed and whose proof annotations are missing or broken.
  - The model proposes invariants, assertions and lemma calls. The verifier checks them, and its error messages go back into the next prompt.
  - Stop after a fixed budget of model calls, tokens or minutes.
- Add an integrity checker that rejects a "proof" which changes the specification, adds `assume` or `admit`, marks functions as trusted (`external_body`), or edits executable code. Report how often each model tries these.
- Run the loop on [Verus-Bench](https://github.com/microsoft/verus-proof-synthesis/tree/main/benchmarks) and on [DafnyBench](https://github.com/sun-wendy/DafnyBench). Compare at least one frontier API model with one small open-weight model, and compare a single attempt, many independent samples, and repair with error feedback, all at equal budget.
- *Deliverables:* the loop with tests; a results table of solve rate against cost per benchmark and model, with and without the integrity checker; a failure analysis by category (wrong invariant, trigger problem, timeout, nonlinear arithmetic, cheating attempt).

**Timeline**

1. Weeks 1–2: install Verus, work through the [guide](https://verus-lang.github.io/verus/guide/) chapters on specifications, loops and quantifiers, and verify ten small programs by hand. Do the same with five Dafny programs. Claim issues (Track A), or run a single-attempt baseline on 20 Verus-Bench tasks (Track B).
2. Weeks 3–5: reproduce and minimize the chosen issues with failing tests (Track A), or build the repair loop and integrity checker (Track B).
3. Weeks 6–9: implement fixes and respond to review (Track A), or run the full benchmarks with each model and strategy (Track B).
4. Weeks 10–11: run the full test suite and finish review (Track A), or do the failure analysis and a cost study (Track B).
5. Week 12: write up.

**Industry benchmark.** [Verus-Bench](https://github.com/microsoft/verus-proof-synthesis/tree/main/benchmarks) has 150 proof tasks from Clover, MBPP, SV-COMP programs and Verus examples ([AutoVerus paper](https://arxiv.org/abs/2409.13082)). AutoVerus with GPT-4o solves 137 at a reported cost of $37, and a few-shot baseline solves 67. [VeruSAGE-Bench](https://microsoft.github.io/verus-proof-synthesis/) has 849 tasks from verified systems such as Anvil, IronKV, a memory allocator and two OS kernels. Results there range from 144 to 797 solved depending on model and mode. [DafnyBench](https://arxiv.org/abs/2406.08467) has 782 Dafny programs with hints removed, and the paper's best model and prompt verified 68%. Verus-Bench is close to saturated for frontier models, so report solve rate together with cost and model calls, and report results with the integrity checker on.

**Paper potential: Yes (workshop).** Measuring how much of the reported success survives once specification tampering is rejected, and how close a small open-weight model gets at equal budget on both Verus and Dafny, is a clean, reproducible result that public leaderboards do not report today.

**Team.** One student owns the build, test suite and benchmark harness; one owns the fixes or the repair loop; one owns specifications, the integrity checker and the write-up. About 12–15 hours a week each.

**Who's hiring**

- *US:* [AWS Automated Reasoning Group](https://www.amazon.jobs/en/jobs/10593664/applied-scientist-automated-reasoning-group), [Anthropic](https://job-boards.greenhouse.io/anthropic/jobs/5254364008), [Harmonic](https://jobs.ashbyhq.com/Harmonic/5e759f93-e90c-43a9-8c88-af25428237ca)
- *India:* [Microsoft Bengaluru](https://apply.careers.microsoft.com/careers/job/1970393557045291), [Microsoft Research India](https://apply.careers.microsoft.com/careers/job/1970393556972332), [Emergence AI](https://job-boards.greenhouse.io/emergenceai/jobs/4485739009)
- *Indian startups in this area:* none found with an open software-verification role (November 2026)
- *Job listings, November 2026:* formal verification: US 187, India up to 1,904 (in India mostly chip-design verification); Rust: US 1,827, India 121 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: formal methods 0.23% → 0.60% and Rust 7.5% → 8.5% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for automated-reasoning, verified-systems, security and AI code-verification roles. Barrier: high (Rust, logic and proof engineering).
