# Finding consistency bugs in distributed databases: Jepsen analysis and deterministic simulation

**6 months · laptop or five small cloud VMs.** A distributed database promises that every read sees the right data even when machines crash, networks split and clocks drift. Those promises often break in ways that normal tests never reach. There are two industry methods for finding these bugs. Jepsen runs the real database on real machines, injects faults, records every operation, and checks the history for anomalies. Deterministic simulation runs the whole system inside a simulator that controls time, network, disk and thread scheduling, so any failing run can be replayed exactly. Two tracks: a Jepsen analysis of TiDB done with its maintainers, and a self-contained track that builds a deterministic simulator for a small Raft key-value store.

**Difficulty: Advanced**

**Skills to start:** Linux, Docker, consistency models (linearizability, snapshot isolation, serializability); Clojure for Track A; Go or Rust for Track B.

**Why it is worth solving.** Jepsen analyses are the industry's public reference for whether databases keep their consistency promises, and most of them report violations ([analyses](https://jepsen.io/analyses)). Code is also changing faster. In Google's 2025 DORA survey, 90% of respondents use AI at work, and AI adoption has "a negative relationship with software delivery stability"; the report names strong automated testing as one of the controls that prevents this ([DORA](https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report)). FoundationDB was built around deterministic simulation from the start. Its whole cluster runs in one process with simulated network, disk and clocks, so every failure replays from a seed ([docs](https://apple.github.io/foundationdb/testing.html), [paper](https://www.foundationdb.org/files/fdb-paper.pdf)). FoundationDB's founders now sell the method as a service at Antithesis, which runs "entire software systems inside a deterministic simulation" ([posting](https://jobs.ashbyhq.com/antithesis/3cdaf5e6-10cc-4142-a5bd-6979efb5f904), [background](https://antithesis.com/blog/is_something_bugging_you/)). Newer databases do the same. Turso's README says it is tested by "a native Deterministic Simulation Testing suite and Antithesis" ([simulator](https://github.com/tursodatabase/turso/tree/main/testing/simulator)), and its issues and pull requests mentioning the simulator grew from 332 (May–Jul 2026) to 603 (Aug–Oct). TigerBeetle tests the same way with its [VOPR](https://github.com/tigerbeetle/tigerbeetle/blob/main/docs/internals/vopr.md), and Amazon S3 validates a storage node with deterministic concurrency testing ([ShardStore, SOSP '21](https://www.cs.utexas.edu/~bornholt/papers/shardstore-sosp21.pdf)).

**What students learn (technical)**

- Consistency models and isolation levels, and the anomalies each one forbids: lost update, write skew, stale read, G-single ([Jepsen consistency map](https://jepsen.io/consistency))
- History checking: recording concurrent operations and checking them with [Elle](https://github.com/jepsen-io/elle) for transactional isolation ([paper](https://arxiv.org/abs/2003.10554)) and with [Porcupine](https://github.com/anishathalye/porcupine) for linearizability
- Fault injection: network partitions, process crashes and pauses, clock skew, disk faults
- Distributed transactions in TiDB: Percolator-style two-phase commit, timestamp oracle, optimistic and pessimistic modes, async commit and 1PC ([isolation levels](https://docs.pingcap.com/tidb/stable/transaction-isolation-levels/))
- Deterministic simulation: one seeded random source, simulated clock, network and disk, controlled task scheduling, exact replay, and shrinking a failing run to a minimal one
- Raft: leader election, log replication, membership and the bugs that appear under partitions ([paper](https://raft.github.io/raft.pdf))

**Track A: open source (TiDB)**

- *Work area, not a fixed issue list.* TiDB's only Jepsen analysis is from 2019, on version 2.1.7 ([analysis](https://jepsen.io/analyses/tidb-2.1.7)). It now ships v26.3. TiDB is growing: issues and pull requests not written by bots went from 1,642 (May–Jul 2026) to 1,855 (Aug–Oct), and in TiKV, its storage layer, from 274 to 370. 145 open transaction bugs in TiDB had no assignee on 2026-11-21. PingCAP runs Jepsen internally ([fork](https://github.com/pingcap/jepsen)), so the maintainers can review results directly. Start from the public [Jepsen TiDB test](https://github.com/jepsen-io/tidb).
- *Example open, unassigned issues (2026-11-21):* [#60446 Jepsen append workload reads a stale value](https://github.com/pingcap/tidb/issues/60446) · [#41955 Jepsen append test with follower reads fails under network errors](https://github.com/pingcap/tidb/issues/41955) · [#70046 pessimistic READ COMMITTED retry commits data mixed from two attempts](https://github.com/pingcap/tidb/issues/70046) · [#70044 1PC commits with an obsolete schema after concurrent DDL](https://github.com/pingcap/tidb/issues/70044) · [#54744 REPEATABLE READ transaction reads a row it already deleted](https://github.com/pingcap/tidb/issues/54744)
- *Work:* update the Jepsen TiDB test to v26.3; add workloads for current features (async commit, 1PC, pessimistic READ COMMITTED, follower and stale reads); run fault campaigns; check histories with Elle; reproduce and minimize the anomalies found, including the issues above, and report them to the maintainers with Jepsen histories attached.
- *Deliverables:* the updated Jepsen test merged or published; anomalies confirmed by the maintainers; a written analysis in the style of a Jepsen report.

**Track B: self-contained**

- Write a small Raft-based key-value store in Go or Rust, starting from the [MIT 6.5840 Raft lab](https://pdos.csail.mit.edu/6.824/labs/lab-raft1.html). Run the whole cluster in one process inside a deterministic simulator. All randomness comes from one seed, and the simulator controls time, message delivery, disk writes and task scheduling. Build it directly, or on [madsim](https://github.com/madsim-rs/madsim), [turmoil](https://github.com/tokio-rs/turmoil) or [shuttle](https://github.com/awslabs/shuttle).
- Inject faults: drop, delay, reorder and duplicate messages; partition the network; crash and restart nodes; lose unsynced writes and corrupt sectors. Check every run with Porcupine. Make each failing seed replay exactly, and shrink it to the shortest faulty schedule.
- Plant known Raft bugs (stale leader reads, committing entries from an old term, skipping fsync) and measure how many seeds and how much time it takes to find each one. Compare with a Jepsen-style test of the same store run on real processes.
- *Deliverables:* the store and simulator with tests; a replay and minimization tool; a report on bugs found, seeds needed per bug and simulated hours per real hour.

**Timeline**

1. Month 1: learn Jepsen and reproduce the 2019 TiDB analysis or one other published analysis (Track A); build the Raft store with unit tests (Track B).
2. Month 2: update the TiDB client and setup to v26.3 and agree on scope with the maintainers (Track A); move the store into the simulator and make runs replay exactly (Track B).
3. Month 3: define workloads and the consistency model TiDB promises for each mode (Track A); add network, crash and disk faults with Porcupine checks (Track B).
4. Month 4: run fault campaigns (Track A); add failure minimization and plant bugs (Track B).
5. Month 5: confirm and minimize findings with the maintainers (Track A); measure time to find each bug, simulation compared with the Jepsen-style test (Track B).
6. Month 6: publish the analysis or report, and a workshop-paper draft.

**Industry benchmark.** The format and depth of published [Jepsen analyses](https://jepsen.io/analyses) (for example [TigerBeetle 0.16.11](https://jepsen.io/analyses/tigerbeetle-0.16.11)); Elle and Porcupine checks with zero unexplained anomalies; for simulation, FoundationDB's and TigerBeetle's standard: every failure replays from a seed, plus simulated time per wall-clock second and seeds needed to find a planted bug.

**Team.** One student owns cluster setup or the simulator core, one workloads and checkers, and one fault campaigns, minimization and the write-up. About 15–20 hours a week each.

**Who's hiring**

- *US:* [Antithesis](https://jobs.ashbyhq.com/antithesis/3cdaf5e6-10cc-4142-a5bd-6979efb5f904), [Cockroach Labs](https://www.cockroachlabs.com/careers/job/?gh_jid=8328236), [Yugabyte](https://job-boards.greenhouse.io/yugabyte/jobs/4720338006)
- *India:* [Yugabyte](https://job-boards.greenhouse.io/yugabyte/jobs/4727518006), [MongoDB](https://www.mongodb.com/careers/job/?gh_jid=8358101)
- *Indian startups in this area:* [Tessell](https://www.entrepreneur.com/en-in/news-and-trends/tessell-raises-usd-60-mn-series-b-to-drive-ai-led/489811), [e6data](https://entrackr.com/2024/09/e6data-raises-10-mn-in-series-a-round-led-by-accel)
- *Job listings, November 2026:* Rust: US 1,827, India 121; distributed systems: US 5,617, India up to 29,100 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: distributed systems 4.2% → 5.5% and Rust 7.5% → 8.5% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Paper potential: Yes (workshop).** How many planted Raft bugs deterministic simulation finds compared with a Jepsen-style test on real processes, and how fast, is a measurable question that suits a systems-testing workshop. A new TiDB analysis with confirmed anomalies is publishable as a report on its own.

**Job fit.** Very high for distributed-database, storage and correctness-testing roles. Barrier: high.
