# Autoformalizing tax rules: Catala, LLM translation and the SARA cases

**12 weeks · laptop.** Tax and benefit rules are written as statutes, but every tax engine has to turn them into code. Errors in that translation reach millions of people. Statutes are hard to translate because they work by exceptions: a general rule, then exceptions to it, then exceptions to those exceptions. Catala is an open-source programming language built for this. It has default logic as a language feature, so each paragraph of law becomes one block of code. It compiles to OCaml, Python, C and JavaScript, and a Z3-based proof plugin can check properties of a program. Large language models can now draft such code from statute text. The open question is how to check the draft, and checking it is the work of this project. Two tracks: an open-source track in the Catala compiler and a self-contained track that needs no upstream merge.

**Difficulty: Intermediate**

**Skills to start:** Python, one functional language (OCaml, Haskell or F#), propositional and first-order logic, reading careful technical prose (statutes, specifications), prompting and calling an LLM API.

**Why it is worth solving.** Governments, companies and AI vendors are all moving rules into executable form, and all of them need to know when the code disagrees with the law:
- **Governments:** France's family-benefits agency CNAF chose Catala, after a comparison, to rebuild its benefit calculators, and signed a partnership with Inria ([CNAF press release](https://caf.fr/professionnels/presse/publications/la-cnaf-et-inria-s-engagent-ensemble-pour-developper-catala-une-solution-souveraine-de-calcul-des)). The IRS published its Direct File tax logic as an open-source [Fact Graph](https://github.com/IRS-Public/fact-graph).
- **Policy modelling:** [PolicyEngine](https://github.com/PolicyEngine/policyengine-us) encodes US federal and state tax and benefit law as code with YAML test cases. It is built to be worked on by AI coding agents ([shared contribution guide](https://github.com/PolicyEngine/.github/blob/main/CONTRIBUTING.md)).
- **AI vendors:** AWS Automated Reasoning checks in Bedrock Guardrails translate a policy document "into a set of formal logic rules", then check model answers against those rules ([docs](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-automated-reasoning-checks.html)).
- **Why LLMs alone fall short:** on [TaxCalcBench](https://arxiv.org/abs/2507.16126), frontier models computed fewer than a third of 51 US returns correctly. A 2026 system that formalizes tax forms into programs and repairs them reached 100% on the same returns ([Law and Order](https://arxiv.org/abs/2610.02792)). Its authors note that earlier work largely relies on hand-written formalizations.

India gives a timely test case. The Income-tax Act, 2025 replaced the 1961 Act from 1 April 2026 ([IBFD](https://www.ibfd.org/news/india-enacts-income-tax-act-2025)). The new regime's slabs give no tax on income up to ₹12 lakh ([PIB](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2098352)), with marginal relief so that earning slightly more never leaves a person worse off ([Business Today](https://www.businesstoday.in/personal-finance/tax/story/budget-2025s-rs12-lakh-tax-break-heres-what-marginal-relief-rebate-means-for-your-income-463025-2025-02-01)). That is exactly the kind of property a verifier can check. The hard parts are:
- Keeping exception structure faithful, so that the code's precedence matches the statute's.
- Telling a wrong translation apart from an ambiguous statute.
- Checking whole-law properties, such as no cliffs and monotonicity, not just individual test cases.

**What students learn (technical)**

- Default logic and prioritized exceptions: how statutes override one another, and how Catala compiles them ([Catala, ICFP 2021](https://arxiv.org/abs/2103.03198); [Catala book](https://book.catala-lang.org))
- Compiler structure for a domain-specific language: surface syntax, desugaring, a default calculus, a lambda calculus and backends ([compiler sources](https://github.com/CatalaLang/catala/tree/master/compiler))
- SMT-based verification of programs: encoding to Z3, verification conditions, counterexamples and false positives ([proof plugin](https://github.com/CatalaLang/catala/tree/master/compiler/verification); [Z3](https://github.com/Z3Prover/z3))
- Autoformalization: an LLM drafts formal code from natural language, then a checker accepts or rejects it, and the errors are fed back for repair
- Evaluation design: separating syntax errors, test failures and property violations; keeping held-out cases that the repair loop never sees
- Logic programs as a baseline formalism: SARA's hand-written Prolog statutes ([SWI-Prolog](https://www.swi-prolog.org))
- Stating and proving properties of rules (monotonicity, no cliffs, bounds) in an SMT solver or a proof assistant ([Lean 4](https://lean-lang.org/theorem_proving_in_lean4/))

**Track A: open source (Catala)**

- *Which track to choose.* Catala is small (about 7 new issues a month, 4 outside pull requests merged in Aug–Oct 2026), so Track B is the main track for most teams. Take Track A as a second deliverable, or choose the PolicyEngine alternate below if your team wants a large issue pool.
- *Work area, not a fixed issue list.* Catala is growing, but it is small. Issues and pull requests not written by bots went from 55 (May–Jul 2026) to 70 (Aug–Oct), with 28 more in November 1–21. Issues alone went from 10 to 21. On 2026-11-21, 74 issues were open, and 22 had no assignee and no linked open pull request. About 7 new issues arrive a month, so pick and announce issues in week 1. The proof plugin is active: a pull request reporting solver errors with their locations was opened on 2026-11-20.
- *Who reviews.* The Inria team writes most of the code. In Aug–Oct, 4 pull requests from 4 authors outside the core team were merged.
- *Contribution rules.* There is no CLA, but the [contributing guide](https://github.com/CatalaLang/catala/blob/master/CONTRIBUTING.md) says that by contributing you disclaim copyright in favour of Inria (the code is Apache-2.0). Each pull request needs one approval from a knowledgeable contributor. Every commit must compile, and code must pass `ocamlformat`. The guide has no AI policy. Ask questions on the project's [Zulip](https://zulip.catala-lang.org/).
- *Claiming issues.* There is no self-assignment, so comment on the issue and post on Zulip with your plan.
- *Example open, unassigned issues (2026-11-21):* [#1081 handling exception-to-exception (blocking) in EDefault: statutory correspondence](https://github.com/CatalaLang/catala/issues/1081) · [#384 easier-to-use counterexamples in the proof back-end](https://github.com/CatalaLang/catala/issues/384) · [#198 account for assertions in proof mode](https://github.com/CatalaLang/catala/issues/198) · [#393 mark up false positives for verification queries](https://github.com/CatalaLang/catala/issues/393) · [#1172 internal errors no longer shown as such in multiple-error mode](https://github.com/CatalaLang/catala/issues/1172)
- *Alternate:* [PolicyEngine/policyengine-us](https://github.com/PolicyEngine/policyengine-us), Python rules-as-code for US tax and benefits.
  - *Growth:* it grows much faster, from 973 issues and pull requests (May–Jul 2026) to 1,362 (Aug–Oct), with 659 in November 1–21.
  - *Supply:* 961 of its 1,051 open issues had no assignee on 2026-11-21.
  - *Who writes the code:* almost all of it comes from PolicyEngine staff. Its guides are written for AI coding agents, and it keeps a [TaxCalcBench comparison](https://github.com/PolicyEngine/policyengine-taxcalcbench).
  - *When to choose it:* if your team wants statute-to-code work with a large issue pool rather than compiler and verifier work.
- *Work:* take two or three issues to merged pull requests, each with a test in the compiler's test suite. Proof-mode issues (#198, #384, #393) need a small Catala program that shows the problem before and after.
- *Deliverables:* merged fixes with tests; for proof work, a before-and-after count of verification queries and false positives on the examples in [catala-examples](https://github.com/CatalaLang/catala-examples).

**Track B: self-contained**

- Build a statute-to-code pipeline for the [SARA](https://nlp.jhu.edu/law/sara) dataset. SARA covers 9 sections of the US Internal Revenue Code, edited to be self-contained, with 376 cases: 276 entailment cases and 100 tax-amount cases, split 256 train and 120 test. Every statute and case also has a hand-written Prolog version.
  - An LLM translates each statute section into Catala, or into Lean 4 as a second target. It is given only the statute text, not the gold Prolog.
  - A checker compiles the code, runs it on the training cases, and feeds compiler errors and failed cases back to the LLM for repair.
  - A separate step translates each case's facts into inputs for the generated code.
- Score in three layers:
  - The share of sections that compile.
  - Accuracy on the 120 test cases, which the repair loop never sees.
  - Properties checked with Catala's proof plugin or proved in Lean, for example that tax never decreases as wages rise within a bracket.
- Compare against three baselines: the LLM answering cases directly, the LLM writing Prolog, and SARA's gold Prolog.
- Extension (India): formalize the new-regime slabs, the ₹12 lakh rebate and marginal relief under the Income-tax Act, 2025. Prove that after-tax income never falls as income rises, and test against hand-computed examples.
- *Deliverables:* the pipeline with tests; a report with per-layer results and an error taxonomy (wrong exception precedence, wrong arithmetic, wrong definitions, ambiguous statute); the India formalization with its proofs.

**Timeline**

1. Weeks 1–2: install Catala ([book](https://book.catala-lang.org)), work through the tutorial and the [US tax code examples](https://github.com/CatalaLang/catala-examples/tree/master/us_tax_code), and run SARA's Prolog cases. Claim issues (Track A), or hand-write one SARA section in Catala as a reference (Track B).
2. Weeks 3–5: reproduce the chosen issues with failing tests (Track A), or build the translate–compile–repair loop (Track B).
3. Weeks 6–9: implement the fixes and respond to review (Track A), or add fact translation, the baselines and the property checks (Track B).
4. Weeks 10–11: measure the effect on the examples (Track A), or run the held-out evaluation and the India extension (Track B).
5. Week 12: write up.

**Industry benchmark.** [SARA](https://arxiv.org/abs/2005.05257) is the standard statutory-reasoning benchmark for tax law, and [LegalBench](https://github.com/HazyResearch/legalbench/tree/main/tasks/sara_numeric) includes its entailment and numeric tasks. Recent work on SARA translates rules into logic programs, using hand-written statute programs ([Jurayj et al., AAAI 2026](https://arxiv.org/abs/2508.21051)). For Catala generation there is a benchmark built on French tax law ([Lorenzo et al., NLLP 2025](https://aclanthology.org/2025.nllp-1.4/)). [TaxCalcBench](https://github.com/column-tax/tax-calc-bench) has 51 full US returns, for testing whether generated code scales from statute sections to complete returns. Report results on the held-out cases only, and report compile, test and property layers separately.

**Paper potential: Yes (workshop).** Published SARA systems start from hand-written statute formalizations. LLM-generated Catala, checked layer by layer on SARA's held-out cases, would be a new result for a venue such as NLLP.

**Team.** One student owns the toolchain, datasets and evaluation harness; one owns the compiler fixes or the translation and repair loop; one owns property checking, the India extension and the write-up. About 12–15 hours a week each.

**Who's hiring**

- *US:* [AWS Automated Reasoning Group](https://www.amazon.jobs/en/jobs/10593664/applied-scientist-automated-reasoning-group), [Harmonic](https://jobs.ashbyhq.com/Harmonic/5e759f93-e90c-43a9-8c88-af25428237ca), [Harvey](https://jobs.ashbyhq.com/harvey/f4d70ed0-010e-40f5-b194-2813e55f6e0c)
- *India:* [Emergence AI Bengaluru](https://job-boards.greenhouse.io/emergenceai/jobs/4485891009), [Rippling Bengaluru](https://ats.rippling.com/rippling/jobs/23b76264-41d7-48c2-97b0-eab190a65067), [Amazon Tax Engine Services, Bengaluru](https://www.amazon.jobs/en/jobs/10557759/software-development-engineer-tax-engine-services)
- *Indian startups in this area:* [Pramaana Labs](https://jobs.ashbyhq.com/pramaana-labs/15fea18c-a088-4de7-a38c-ac86e8088f41)
- *Job listings, November 2026:* formal verification: US 187, India up to 1,904 (in India mostly chip-design verification); LLM: US 7,914, India 22,402 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: formal methods 0.23% → 0.60% and LLMs 11.3% → 13.0% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for tax-engine, compliance-automation, legal-AI and automated-reasoning roles. Barrier: medium (default logic, a functional language and SMT basics).
