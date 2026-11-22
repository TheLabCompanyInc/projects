# Ceph data path: erasure coding, recovery and scrub

**12 weeks · Linux machine with an SSD.** Ceph is the leading open-source distributed storage system: it spreads data across many machines, keeps it safe through replication or erasure coding, and repairs it when disks or machines fail. Fix correctness bugs in its storage core (RADOS) where data is written, recovered and checked, and measure the effect. Two tracks: an open-source track in Ceph and a self-contained track that needs no upstream merge.

**Difficulty: Advanced**

**Skills to start:** C++, Linux, operating-systems basics (files, processes, threads), basic distributed systems.

**Why it is worth solving.** Every large storage system must keep data correct while hardware fails, and erasure coding (storing data as k pieces plus m parity pieces instead of full copies) is how they cut storage cost without losing safety. Ceph's core is where this happens, and it is active: Ceph pull requests labelled `core` went from 445 (May–Jul 2026) to 684 (Aug–Oct). The design is described in the [Ceph paper (OSDI 2006)](https://www.usenix.org/conference/osdi-06/ceph-scalable-high-performance-distributed-file-system).

**What students learn (technical)**

- How Ceph places data: placement groups and the CRUSH placement algorithm
- Replication against erasure coding: the k+m maths, partial writes, and reading data when a piece is missing
- Recovery and backfill: how a cluster rebuilds data after a failure, and how much network and disk that costs
- Scrub: how a storage system detects silent corruption and repairs it
- Testing a distributed system under failure with Ceph's own test framework ([teuthology](https://github.com/ceph/teuthology)) and fault injection
- Profiling an IO path and measuring throughput and latency with [fio](https://github.com/axboe/fio)

**Track A: open source (Ceph)**

- *Work area, not a fixed issue list.* New bugs in Ceph's core arrive every week: 687 RADOS issues were filed between May and November 2026. Pick issues in week 1 from the [RADOS tracker](https://tracker.ceph.com/projects/rados/issues).
- *Example open, unassigned issues (2026-11-21):* [83356 optimized erasure-coding recovery aborts on a zero-length buffer](https://tracker.ceph.com/issues/83356) · [83357 an erasure-coded replica asserts during a stress test](https://tracker.ceph.com/issues/83357) · [83304 scrub's statistics repair overwrites the whole stats block](https://tracker.ceph.com/issues/83304) · [83287 a recovery test's benchmark write hangs](https://tracker.ceph.com/issues/83287) · [83365 erasure-coding stress-test cleanup exceeds its time limit](https://tracker.ceph.com/issues/83365)
- *Work:* reproduce two or three bugs on a development cluster, fix them with tests, and measure the IO path before and after.
- *Deliverables:* merged fixes and tests; before-and-after measurements.

**Track B: self-contained**

- Build a small distributed object store in C++ or Rust across several processes: place objects with a hash-based scheme, store them with Reed–Solomon erasure coding (using a library such as [ISA-L](https://github.com/intel/isa-l)), serve reads when pieces are missing, and rebuild after a simulated disk failure.
- Add a scrub that detects injected corruption, and compare erasure coding with three-way replication on storage used, recovery traffic and read latency.
- *Deliverables:* the store with tests; a report comparing replication and erasure coding under failures.

**Timeline**

1. Weeks 1–3: build Ceph and run a development cluster with `vstart.sh`; land one small fix.
2. Weeks 4–5: reproduce chosen bugs (Track A) or build placement and erasure coding (Track B).
3. Weeks 6–10: fix bugs with tests (Track A) or add recovery, scrub and failure tests (Track B).
4. Weeks 11–12: measure with fio before and after; write up.

**Industry benchmark.** [fio](https://github.com/axboe/fio) throughput and latency, and recovery time, on the same cluster before and after; Ceph's teuthology suites for correctness; for Track B, storage overhead, recovery traffic and read latency of erasure coding against replication.

**Team.** One student owns the cluster and tests, one the fixes or the store, and one measurement. About 12–15 hours a week each.

**Who's hiring**

- *India:* [Together AI](https://jobs.generalcatalyst.com/companies/together-ai-2/jobs/92846200-staff-engineer-distributed-storage-and-hpc-ai-infrastructure), [Yugabyte](https://job-boards.greenhouse.io/yugabyte)
- *Indian startups in this area:* [e6data](https://yourstory.com/2024/09/e6data-raises-10-million-series-a-round-led-gen-ai-accel-enterprise), [CtrlB](https://inc42.com/buzz/ctrlb-raises-2-5-mn-to-help-enterprises-cut-observability-costs)
- *Job listings, November 2026:* C++: India 11,621 (no reliable US count); Rust: US 1,827, India 121; distributed systems: US 5,617, India up to 29,100 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: distributed systems 4.2% → 5.5% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** Very high for storage and distributed-systems roles. Barrier: high (C++ and a large codebase).
