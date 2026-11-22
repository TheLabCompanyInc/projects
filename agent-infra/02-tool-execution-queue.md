# Tool execution queues for AI agents: fair, loss-free dispatch to shared workers

**12 weeks · laptop or multi-core Linux machine.** AI agents call tools: they run code, search, query databases and call APIs. When many agents share a pool of tool workers, a queue sits between them. It has to deliver every request exactly once, stay fair so one busy agent cannot starve the others, respect concurrency limits, and survive crashes, all without adding much latency. Hatchet is an open-source, Postgres-backed engine that does this for background tasks and AI agents. Fix correctness bugs in its queue and scheduler, and measure throughput, p99 latency and lost work before and after. Two tracks: an open-source track in Hatchet and a self-contained track that needs no upstream merge.

**Difficulty: Advanced**

**Skills to start:** Go; threads, locks and atomics; SQL basics; Linux.

**Why it is worth solving.** Agent frameworks now run tool calls on durable task engines rather than in-process loops. Pydantic AI agents "run durably, surviving crashes and restarts, on Temporal, DBOS, Prefect, Restate, AWS Lambda" and others ([Pydantic AI](https://ai.pydantic.dev/durable_execution/overview/)). The OpenAI Agents SDK documents integrations with Temporal, Restate and DBOS ([OpenAI Agents SDK](https://openai.github.io/openai-agents-python/running_agents/)). AWS built durable functions for "orchestrating agentic AI applications" that run for up to a year ([AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html)). Underneath each one is a queue that has to dispatch work fast and never lose it. In memory, the standard low-latency design is a bounded ring buffer ([LMAX Disruptor](https://lmax-exchange.github.io/disruptor/disruptor.html)). Durable engines add leases, acknowledgements and per-key fairness on top, and that is where the bugs are.

**What students learn (technical)**

- Bounded queues: mutex and condition-variable queues compared with lock-free ring buffers ([Vyukov's bounded MPMC queue](https://www.1024cores.net/home/lock-free-algorithms/queues/bounded-mpmc-queue)), false sharing and backpressure
- Memory ordering and finding concurrency bugs with race detectors and model checkers ([Go race detector](https://go.dev/doc/articles/race_detector), [loom](https://github.com/tokio-rs/loom))
- Delivery semantics: at-most-once, at-least-once and effectively-once; leases, acknowledgements and redelivery after a crash
- Postgres as a queue: row locking with `SKIP LOCKED` ([SELECT](https://www.postgresql.org/docs/current/sql-select.html)) and wake-ups with [LISTEN/NOTIFY](https://www.postgresql.org/docs/current/sql-notify.html), and the lost-wake-up race
- Fair scheduling across tenants: per-key concurrency limits, round robin, priority and rate limits ([concurrency](https://docs.hatchet.run/v1/concurrency), [priority](https://docs.hatchet.run/v1/priority), [rate limits](https://docs.hatchet.run/v1/rate-limits))
- Worker slots and assignment: affinity, slot release and slot leaks ([worker affinity](https://docs.hatchet.run/v1/advanced-assignment/worker-affinity), [manual slot release](https://docs.hatchet.run/v1/advanced-assignment/manual-slot-release))
- Measuring throughput and tail latency correctly, including coordinated omission ([HdrHistogram](https://github.com/HdrHistogram/HdrHistogram))

**Track A: open source (Hatchet)**

- *Work area, not a fixed issue list.* Hatchet is growing. Issues and pull requests not written by bots went from 572 (May–Jul 2026) to 670 (Aug–Oct), and issues alone from 89 to 93. 49 open issues had no assignee on 2026-11-21. The issues below are examples. Pick and announce yours in week 1. Hatchet's [AI policy](https://github.com/hatchet-dev/hatchet/blob/main/AI_POLICY.md) requires AI use to be disclosed, and AI-assisted pull requests are accepted only for issues marked accepted, so get your issue accepted by the maintainers first.
- *Example open, unassigned issues (2026-11-21):* [#5527 Postgres message queue loses messages read by an engine that crashes](https://github.com/hatchet-dev/hatchet/issues/5527) · [#4778 round-robin concurrency admits more than maxRuns on a cold engine](https://github.com/hatchet-dev/hatchet/issues/4778) · [#4937 scheduler ignores cancellation and permanently leaks worker slots](https://github.com/hatchet-dev/hatchet/issues/4937) · [#5584 lost wake-up delays Postgres queue messages by up to one second](https://github.com/hatchet-dev/hatchet/issues/5584) · [#4975 manual slot release leaves worker capacity occupied](https://github.com/hatchet-dev/hatchet/issues/4975)
- *Work:* reproduce two or three issues in a local Hatchet with a deterministic test (crash injection, forced interleavings), fix them with tests, and measure lost work, over-admission and dispatch latency before and after.
- *Deliverables:* merged fixes with tests; before-and-after measurements.

**Track B: self-contained**

- Build a tool-execution queue in C++, Rust or Go. Many simulated agents submit tool requests and a pool of shared workers runs simulated tool calls of varying length. Implement two bounded queues, one with a mutex and one a lock-free ring buffer, and pass 1 million requests with zero loss and zero duplicates.
- Extend it with what agent platforms need: per-agent fair scheduling (so one agent cannot starve the others), per-agent concurrency limits, and crash safety through leases and acknowledgements, so that killing a worker mid-call causes a redelivery rather than a lost request.
- *Deliverables:* the queues with race-detector and model-checker tests; a report on throughput and p99 latency as agents and workers grow, compared with [crossbeam](https://github.com/crossbeam-rs/crossbeam) or [rigtorp/MPMCQueue](https://github.com/rigtorp/MPMCQueue), plus fairness and crash-recovery results.

**Timeline**

Twelve weeks, because reproducing scheduler races in a Go engine on Postgres (Track A), or adding fairness and crash safety on top of in-memory queues (Track B), takes longer than building the queues alone.

1. Weeks 1–2: [self-host Hatchet](https://docs.hatchet.run/self-hosting) and set up the [development environment](https://github.com/hatchet-dev/hatchet/blob/main/CONTRIBUTING.md); run [hatchet-loadtest](https://github.com/hatchet-dev/hatchet/tree/main/cmd/hatchet-loadtest); pick issues and get them accepted.
2. Weeks 3–5: reproduce the chosen issues with deterministic tests (Track A), or build the mutex and ring-buffer queues and the simulated workers, counting every request end to end (Track B).
3. Weeks 6–9: fix the issues with tests (Track A), or add fair scheduling, concurrency limits and lease-based crash recovery (Track B).
4. Weeks 10–11: measure throughput, p99 latency and lost or duplicated work at increasing numbers of agents and workers.
5. Week 12: write up.

**Industry benchmark.** The [OpenMessaging Benchmark](https://github.com/openmessaging/benchmark) method: throughput and p99 end-to-end latency at fixed publish rates, recorded with HdrHistogram corrected for coordinated omission. Add zero lost and zero duplicated requests across injected crashes. For Track B, compare against the [LMAX Disruptor](https://lmax-exchange.github.io/disruptor/disruptor.html) results, which report a mean latency per hop of 52 nanoseconds against 32,757 nanoseconds for ArrayBlockingQueue on their hardware. For Track A, report Hatchet's own [hatchet-loadtest](https://github.com/hatchet-dev/hatchet/tree/main/cmd/hatchet-loadtest) before and after.

**Team.** One student owns the test setup and crash injection, one the fixes or the queues, and one measurement. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Temporal](https://jobs.ashbyhq.com/temporal/25ab987b-b07e-424b-8ce9-eb10de739a7f), [Restate](https://jobs.ashbyhq.com/restate/fe90faab-5417-4034-b915-0770e2477a73)
- *India:* [Databricks](https://job-boards.greenhouse.io/databricks/jobs/7647294002), [MongoDB](https://job-boards.greenhouse.io/mongodb/jobs/8071475)
- *Indian startups in this area:* [Composio](https://entrackr.com/news/agentic-ai-startup-composio-raises-25-mn-led-by-lightspeed-9525112), [TrueFoundry](https://entrackr.com/news/peak-xv-backed-truefoundry-secures-19-mn-in-series-a-funding-8697254)
- *Job listings, November 2026:* distributed systems: US 5,617, India up to 29,100; Rust: US 1,827, India 121 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: AI agents 10.6% → 20.3% and Postgres 14.3% → 18.6% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for agent-platform, distributed-systems and low-latency infrastructure roles. Barrier: medium-high (concurrency and delivery semantics).
