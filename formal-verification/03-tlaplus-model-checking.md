# Model checking distributed protocols with TLA+: TLC, a replicated log and trace validation

**12 weeks · laptop.** A distributed protocol such as a replicated log or a lease looks simple on a whiteboard, but its bugs appear only under rare orderings of messages, crashes and leader changes. Tests seldom reach those orderings. TLA+ is a language for writing a protocol as a precise state machine, and TLC is its model checker: it explores every reachable state of a small instance and returns a step-by-step counterexample when an invariant fails. Trace validation then checks that a real implementation's logged behaviour is allowed by the spec. Work on TLC itself and the community spec collection, or write and model-check your own spec of a Kafka-style log or an etcd-style lease. Two tracks: an open-source track in the TLA+ tools and a self-contained track that needs no upstream merge.

**Difficulty: Beginner to intermediate**

**Skills to start:** discrete mathematics (sets, functions, predicate logic), concurrency basics (interleavings, races, message loss), reading Java or Go code, git.

**Why it is worth solving.** Teams that build storage and coordination systems write TLA+ specs before and alongside code. AWS reports using it on S3, DynamoDB and other core services ([How AWS uses formal methods](https://lamport.azurewebsites.net/tla/formal-methods-amazon.pdf)). MongoDB checked its replication protocol against TLA+ ([eXtreme Modelling in Practice, VLDB](https://www.vldb.org/pvldb/vol13/p1346-davis.pdf)). Microsoft used it to pin down Azure Cosmos DB's consistency levels ([ICSE-SEIP paper](https://arxiv.org/abs/2210.13661)), and bound a TLA+ spec of the Confidential Consortium Framework to its C++ implementation, finding "six subtle bugs in the design and implementation before they could impact production" ([NSDI 2025](https://www.usenix.org/conference/nsdi25/presentation/howard)). Datadog [models designs in TLA+](https://www.datadoghq.com/blog/engineering/formal-modeling-and-simulation/) before building them. etcd's Raft library ships a TLA+ spec with a [trace-validation harness](https://github.com/etcd-io/raft/tree/main/tla), and Kafka's replication, KRaft and transaction protocols have public [TLA+ specs](https://github.com/Vanlightly/kafka-tlaplus). The checker has to be sound and fast for any of this to work. A race in TLC or a wrong "No error has been found" means a buggy design passes. AI raises the stakes in both directions. LLMs can now draft TLA+ specs, but [SysMoBench](https://arxiv.org/abs/2509.23130) finds they handle a spinlock well and a real Raft implementation poorly, and specs that parse can still be wrong. The hard parts are:
- Keeping state spaces small enough to check (abstraction, symmetry, bounded models) without hiding the bug.
- Writing the right invariants and liveness properties, and noticing when a property holds only because nothing happens.
- Connecting the spec to real code, so that a verified design is the design that actually runs.

**What students learn (technical)**

- Systems as state machines: initial predicates, next-state relations, stuttering, and fairness ([Specifying Systems](https://lamport.azurewebsites.net/tla/book-02-08-08.pdf); [Learn TLA+](https://learntla.com))
- Safety and liveness: invariants, action properties (`[][A]_v`), temporal formulas, and why vacuous success is a trap
- Explicit-state model checking: breadth-first search, state fingerprints and collision probability, multi-worker checking, checkpoints and recovery ([TLA+ tools](https://lamport.azurewebsites.net/tla/tla.html))
- Fighting state explosion: symmetry sets, state constraints, small-scope models, and random simulation as a complement to exhaustive search; symbolic checking with [Apalache](https://github.com/apalache-mc/apalache) as a contrast
- Replicated-log protocols: leaders, epochs, in-sync replicas, high watermarks, truncation after failover ([KIP-101](https://cwiki.apache.org/confluence/display/KAFKA/KIP-101+-+Alter+Replication+Protocol+to+use+Leader+Epoch+rather+than+High+Watermark+for+Truncation)), and leases with time-to-live and keep-alive ([etcd lease API](https://etcd.io/docs/v3.5/learning/api/))
- Trace validation: instrumenting an implementation and checking its logs against the spec ([Validating Traces of Distributed Programs Against TLA+ Specifications](https://arxiv.org/abs/2404.16075))
- Evaluating LLM-written specs and invariants: syntax checks are not enough; conformance and bug-finding are the real tests ([SysMoBench](https://arxiv.org/abs/2509.23130))

**Track A: open source (tlaplus/tlaplus and tlaplus/Examples)**

- *Work area, not a fixed issue list.* The TLA+ tools are growing. In [tlaplus/tlaplus](https://github.com/tlaplus/tlaplus), issues and pull requests not written by bots went from 14 (May–Jul 2026) to 105 (Aug–Oct), with 10 more in November 1–21. One maintainer wrote 56 of the 105; without him the count still rose from 10 to 49. New issues arrive at 3–19 a month (15 in September, 19 in October). On 2026-11-21, 181 of 208 open issues had no assignee and no linked open pull request, many of them tagged by component (TLC, SANY, PlusCal) and some "good first issue". The spec collection [tlaplus/Examples](https://github.com/tlaplus/Examples) (108 specification directories, most checked in CI) went from 6 to 34 issues and pull requests over the same periods, mostly new or updated specs; it has only 5 open issues, so contributions there are new specs rather than issue fixes.
- *Who reviews.* Most work comes from maintainers. In Aug–Oct, tlaplus/tlaplus merged 8 pull requests from 3 outside authors and tlaplus/Examples merged 8 from 3 outside authors. The [contributing guide](https://github.com/tlaplus/tlaplus/blob/master/CONTRIBUTING.md) says a large unannounced pull request "is very unlikely to be merged".
- *Contribution rules.* There is no CLA; commits need a DCO `Signed-off-by` line, which CI checks ([DEVELOPING.md](https://github.com/tlaplus/tlaplus/blob/master/DEVELOPING.md)). Comment on the issue before starting, keep diffs small, and add tests first, ideally in a separate pull request. A monthly community meeting is the place to introduce your plan. The Examples [AI policy](https://github.com/tlaplus/Examples/blob/master/AI_POLICY.md) requires disclosing all AI use, forbids AI-written issue and pull request text, and requires that you can explain every line of TLA+ you submit. New specs follow the [spec contribution guide](https://github.com/tlaplus/Examples/blob/master/CONTRIBUTING.md), including a `manifest.json` with model runtimes and results.
- *Claiming issues.* There is no self-assignment. Comment with your plan in week 1 and wait for a maintainer's reply before writing code.
- *Example open, unassigned issues (2026-11-21):* [#1486 TLCSet/TLCGet are racy with multiple workers](https://github.com/tlaplus/tlaplus/issues/1486) · [#1496 promote `[][A]_v` properties with variable-level A to invariants](https://github.com/tlaplus/tlaplus/issues/1496) · [#1336 TLC fails to evaluate ENABLED (x') when the body is a primed variable](https://github.com/tlaplus/tlaplus/issues/1336) · [#1041 distinct exit codes for action-property and liveness violations](https://github.com/tlaplus/tlaplus/issues/1041) · [Examples #109 Bakery-Boulangerie specs don't satisfy DeadlockFree or StarvationFree](https://github.com/tlaplus/Examples/issues/109)
- *AI-related work.* [#1196](https://github.com/tlaplus/tlaplus/issues/1196), labelled "good first issue", asks for a curated TLA+ dataset and benchmark for evaluating LLMs. It is open and unassigned, but broad, so agree on a narrow first slice with the maintainers.
- *Work:* take two or three issues to merged pull requests, or contribute one new spec to Examples with CI-checked models. #1486 had an earlier fix attempt closed without merging; read that discussion first. TLC fixes need a unit or regression test that fails before the change. #1041 changes exit codes that the Examples CI scripts decode, so coordinate both repositories.
- *Deliverables:* merged fixes with tests, or a merged spec with its manifest and README; for TLC changes that touch the checking loop, before-and-after timings on Examples models.

**Track B: self-contained**

- Write a TLA+ spec of a Kafka-style replicated log: a leader per epoch, followers that fetch, an in-sync replica set, a high watermark, acknowledgements, crashes and leader election. State the properties: no acknowledged record is lost, replicas agree on every committed offset, the high watermark never goes backwards, and committed records are eventually readable when the system is stable.
- Inject known bugs, each behind a constant so one spec covers all variants:
  - Truncate to the high watermark on restart instead of using leader epochs (the problem KIP-101 fixed).
  - Allow unclean leader election.
  - Acknowledge before the in-sync replicas have the record.
  - Advance the high watermark from a stale view of follower progress.
- Model-check every variant with TLC. Report distinct states, depth, time to the first counterexample and counterexample length, and show how symmetry sets and state constraints change those numbers. Compare with simulation mode, and check one variant with Apalache.
- Alternative subject: an etcd-style lease (grant, keep-alive, revoke, expiry, leader change, bounded clock drift) with the property that two clients never both believe they hold the lease. Inject a lease extended by a deposed leader and a keep-alive that ignores clock drift. The [Jepsen etcd analysis](https://jepsen.io/analyses/etcd-3.4.3) explains why leases do not give mutual exclusion on their own.
- Trace validation: write a small implementation in Go or Python with logging at each state transition, run it under random faults, and check the logs against the spec, following the pattern of etcd-io/raft's [harness](https://github.com/etcd-io/raft/tree/main/tla). Show that a bug planted only in the implementation is caught by trace validation and not by model checking.
- Optional AI study: ask an LLM to write invariants from a prose description of the protocol, then measure how many injected bugs those invariants catch compared with your own.
- *Deliverables:* the spec with all variants and TLC configs; a report on states, time and counterexamples per bug; the instrumented implementation with its trace-validation results.

**Timeline**

1. Weeks 1–2: learn TLA+ with Learn TLA+ and the [VS Code extension](https://github.com/tlaplus/vscode-tlaplus); build TLC and run several Examples models, including [raft](https://github.com/tlaplus/Examples/tree/master/specifications/raft). Claim issues (Track A) or write the replicated-log state machine (Track B).
2. Weeks 3–4: reproduce the chosen issues with failing tests (Track A), or add properties and check the correct spec at small sizes (Track B).
3. Weeks 5–8: implement fixes and respond to review (Track A), or add the injected bugs, symmetry and constraints, and collect counterexamples (Track B).
4. Weeks 9–11: measure the changes on Examples models (Track A), or build the implementation and trace validation, plus the optional LLM study (Track B).
5. Week 12: write up.

**Industry benchmark.** The [tlaplus/Examples](https://github.com/tlaplus/Examples) collection is the shared regression corpus for TLA+ tools. Each spec's `manifest.json` ([schema](https://github.com/tlaplus/Examples/blob/master/manifest-schema.json)) records model runtime, expected result and, for models CI runs to completion, `distinctStates`, `totalStates` and `stateDepth` that every TLC change must reproduce. Use these models for before-and-after timings and report distinct states per second at several worker counts. For the AI study, [SysMoBench](https://arxiv.org/abs/2509.23130) is the public benchmark for LLM-written TLA+ of real systems, scoring syntax, runtime correctness, conformance to the code and invariant correctness; it includes etcd Raft.

**Team.** One student owns the toolchain, the Examples models and measurement; one owns the fixes or the protocol spec and its bug variants; one owns trace validation, the optional LLM study and the write-up. About 12–15 hours a week each.

**Who's hiring**

- *US:* [AWS](https://www.amazon.jobs/en/jobs/10593664/applied-scientist-automated-reasoning-group), [ClickHouse](https://jobs.ashbyhq.com/clickhouse/962f45f3-d8d3-4073-add2-af763f7c3ffb), [Supabase](https://jobs.ashbyhq.com/supabase/7c5eb3fc-1087-4c1c-b3a2-a19fe01dd259)
- *India:* [NVIDIA Bengaluru](https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite/job/India-Bengaluru/Senior-System-Software-Engineer---DRIVEOS-Platform-Team_JR2014621), [Microsoft Bengaluru](https://apply.careers.microsoft.com/careers/job/1970393557045291), [Oracle Cloud Bengaluru](https://careers.oracle.com/en/sites/jobsearch/job/347917)
- *Indian startups in this area:* none found with a current TLA+ or distributed-systems verification posting (November 2026)
- *Job listings, November 2026:* formal verification: US 187, India up to 1,904 (in India mostly chip-design verification); distributed systems: US 5,617, India up to 29,100 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: formal methods 0.23% → 0.60% and distributed systems 4.2% → 5.5% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for distributed storage, database, streaming and coordination-service roles, and for automated-reasoning teams. Barrier: low to moderate (discrete mathematics and concurrency; no systems language needed for Track B).
