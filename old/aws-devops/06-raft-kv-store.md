# Inside a production Raft library: linearizable reads, leader leases and membership changes in openraft

**12 weeks · laptop.** Most services that need consensus use a Raft library and do not write their own. etcd, which stores Kubernetes state, is built on one. The basic algorithm is well understood; the bugs live in the parts around it. Reads must be linearizable without paying a network round trip each time. Leader leases must not let a deposed leader serve stale data. Members must be added and removed while the cluster keeps running. Work on these parts in openraft, a growing Rust Raft library. Measure read latency, failover availability and correctness under faults, and check every run for linearizability. Two tracks: an open-source track in openraft and a self-contained track that needs no upstream merge.

**Difficulty: Advanced**

**Skills to start:** Rust, async programming, the Raft paper, basic networking and RPC.

**Why it is worth solving.** A Raft leader can answer a read safely in one of two ways. With read index, it confirms its leadership with a majority before each read, which costs one round trip. With a lease, it answers locally while a time-bounded lease is valid ([openraft read protocol](https://docs.rs/openraft/latest/openraft/docs/protocol/read/index.html), [Raft dissertation](https://github.com/ongardie/dissertation)). Leases are hard to get right. LeaseGuard (SIGMOD '26) makes the log itself the lease, specifies it in TLA+, and reports cutting consistent-read overhead from one round trip to zero, with 99% of reads succeeding immediately on a new leader ([paper](https://arxiv.org/abs/2512.15659)). Bugs in this area are still being reported in widely used libraries. In hashicorp/raft, a stale leader can hold its lease indefinitely during a disk stall ([#666](https://github.com/hashicorp/raft/issues/666)). In etcd-io/raft, a follower crash during a joint membership change can elect a leader missing committed entries ([#558](https://github.com/etcd-io/raft/issues/558)). AI infrastructure depends on this layer: NVIDIA Dynamo's fault-tolerance suite terminates each member of a 3-node etcd cluster, the leader included, while vLLM, SGLang and TRT-LLM serve traffic ([etcd HA tests](https://github.com/ai-dynamo/dynamo/tree/main/tests/fault_tolerance/etcd_ha)). openraft ships its own Jepsen harness and deterministic simulation tests ([jepsen](https://github.com/databendlabs/openraft/tree/main/jepsen), [turmoil tests](https://github.com/databendlabs/openraft/tree/main/tests-turmoil)), so changes can be checked the way the industry checks them.

**What students learn (technical)**

- Linearizable reads in Raft: read index, leader leases, and the clock assumptions behind each ([openraft read protocol](https://docs.rs/openraft/latest/openraft/docs/protocol/read/index.html), [leader lease](https://docs.rs/openraft/latest/openraft/docs/data/leader_lease/index.html))
- Lease safety: the log as the lease, Leader Completeness, clock drift bounds, and the "faux leader" whose disk has failed ([LeaseGuard](https://arxiv.org/abs/2512.15659))
- Membership changes: joint consensus, learners, and changes that run in parallel with failures ([joint consensus](https://docs.rs/openraft/latest/openraft/docs/cluster_control/joint_consensus/index.html), [dynamic membership](https://docs.rs/openraft/latest/openraft/docs/cluster_control/dynamic_membership/index.html))
- Leader stability: Pre-Vote, election timeouts as deadlines, and avoiding disruptive elections
- Separating apply, persistence and client response, and what "applied" means for reads
- Linearizability checking of concurrent histories with [Porcupine](https://github.com/anishathalye/porcupine), and black-box fault testing with Jepsen
- Measuring read and write latency percentiles, failover time and read availability during failover

**Track A: open source (openraft)**

- *Work area, not a fixed issue list.* openraft is growing. Issues and pull requests not written by bots went from 159 (May–Jul 2026) to 336 (Aug–Oct), and issues alone from 27 to 99. There were 221 more in November 1–21 alone. Twenty-seven pull requests from 12 outside contributors were merged in Aug–Oct. On 2026-11-21, 18 open issues had no assignee and no linked open pull request. That pool is small, but 21–55 new issues arrived each month in Aug–Oct, most written as scoped tasks with a suggested fix. Before opening a pull request, run `make verify` and squash to one or two commits. Public API changes carry a `#[since]` attribute. AI-assisted code is accepted only if you can defend every line ([CONTRIBUTING](https://github.com/databendlabs/openraft/blob/main/CONTRIBUTING.md)). The issues below are examples: pick and announce yours in week 1, and post a short design on feature issues before writing code.
- *Example open, unassigned issues (2026-11-21):* [#1651 implement the LeaseGuard leader lease protocol](https://github.com/databendlabs/openraft/issues/1651) · [#2458 a benchmark workload with real transport and failures](https://github.com/databendlabs/openraft/issues/2458) · [#2457 groups keep progressing while one group's state machine is blocked](https://github.com/databendlabs/openraft/issues/2457) · [#2353 integration tests for asynchronous apply visibility, ordering and recovery](https://github.com/databendlabs/openraft/issues/2353) · [#167 keep leadership while campaigning at a higher vote](https://github.com/databendlabs/openraft/issues/167)
- *Work:* take one feature issue (#1651 or #167) or two test and benchmark issues to merged pull requests. Changes to reads, leases or elections need tests in the deterministic suite and a Jepsen run with a clean linearizability check. Benchmark issues need numbers from the [benchmarks](https://github.com/databendlabs/openraft/tree/main/benchmarks) directory before and after. #1651 and #167 are large, so agree on scope on the issue first.
- *Deliverables:* merged pull requests with tests; before-and-after read latency, failover time or throughput measurements.

**Track B: self-contained**

- Build a small key-value service on openraft from the gRPC example ([raft-kv-memstore-grpc](https://github.com/databendlabs/openraft/tree/main/examples/raft-kv-memstore-grpc)), one process per node on localhost.
- Implement three read paths: through the log, read index, and a lease (classic heartbeat lease, and LeaseGuard following the paper's specification). Add an option that serves stale follower reads, as a control.
- Build a fault harness that kills nodes, partitions the network, pauses a node's disk writes, and skews one node's clock. Record every operation's start, end and result, and check each history with Porcupine.
- Plant known bugs: a lease that ignores clock drift, a read served before the new leader commits an entry in its term, and a membership change that skips the joint phase. Measure how often and how quickly the harness catches each one.
- Run membership changes (add, remove and replace a voter) during faults and measure availability throughout.
- *Deliverables:* the service and harness with tests; for each read path, read latency p50/p99, read availability during failover and linearizability violations found; a report on the planted bugs.

**Timeline**

1. Weeks 1–2: read the Raft paper and openraft's read and membership docs; run the gRPC example and the Jepsen harness; pick issues (Track A) or design the service (Track B).
2. Weeks 3–4: build the fault harness and Porcupine checking; reproduce the chosen issues with tests (Track A).
3. Weeks 5–7: implement the read paths or the chosen feature, with tests.
4. Weeks 8–9: membership changes under faults; plant bugs and measure detection.
5. Weeks 10–11: measure latency, failover and read availability for each read path.
6. Week 12: write-up.

**Industry benchmark.** LeaseGuard's published evaluation ([SIGMOD '26](https://arxiv.org/abs/2512.15659)) gives the reference numbers: round trips per consistent read, and the share of reads that succeed on a newly elected leader. Compare against it for each read path. For correctness, use the industry standard set by [Jepsen analyses](https://jepsen.io/analyses): Porcupine checks of the recorded histories with zero unexplained violations, under partitions, crashes and clock skew. Report latency percentiles and failover time over repeated runs, not averages.

**Team.** One student owns the service and transport, one the read paths or the openraft feature, and one the fault harness, Porcupine checking and measurement. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Cockroach Labs](https://www.cockroachlabs.com/careers/job/?gh_jid=8328236), [Yugabyte](https://job-boards.greenhouse.io/yugabyte/jobs/4720338006), [Temporal](https://jobs.ashbyhq.com/temporal/ceb3ae3d-3a72-4067-b13d-44350a143195)
- *India:* [Yugabyte](https://job-boards.greenhouse.io/yugabyte/jobs/4727518006), [Databricks](https://databricks.com/company/careers/open-positions/job?gh_jid=7647294002)
- *Indian startups in this area:* [Tessell](https://www.entrepreneur.com/en-in/news-and-trends/tessell-raises-usd-60-mn-series-b-to-drive-ai-led/489811), [e6data](https://entrackr.com/2024/09/e6data-raises-10-mn-in-series-a-round-led-by-accel)
- *Job listings, November 2026:* distributed systems: US 5,617, India up to 29,100; Rust: US 1,827, India 121 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: distributed systems 4.2% → 5.5% and Rust 7.5% → 8.5% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** Very high for distributed-database, storage and infrastructure roles. Barrier: high (Rust, consensus and correctness testing).
