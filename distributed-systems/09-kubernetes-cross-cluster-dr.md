# Cross-cluster disaster recovery for stateful Kubernetes applications

**6 months · Linux workstation.** When a whole cluster or region fails, a database running on Kubernetes has to come back up on a second cluster with almost no lost writes, quickly, and without two copies ever accepting writes at once. That takes continuous replication of volumes between clusters, a controller that decides when to fail over and moves the application, and fencing so the failed side cannot come back and corrupt data. Fix failover and replication bugs in Ramen, the open-source disaster-recovery orchestrator for Kubernetes, and measure data loss and recovery time under database load. Two tracks: an open-source track in Ramen and a self-contained track that needs no upstream merge.

**Difficulty: Advanced**

**Skills to start:** Go, Kubernetes (controllers, persistent volumes, custom resources), Linux networking, databases (PostgreSQL basics, write-ahead logs).

**Why it is worth solving.** Outages are expensive: 57% of operators say their latest major outage cost more than $100,000, and one in five more than $1 million ([Uptime Institute Annual Outage Analysis 2026](https://intelligence.uptimeinstitute.com/resource/annual-outage-analysis-2026)). Regulators now require recovery to be proven, not assumed. India's Reserve Bank requires recovery point and recovery time objectives (RPO, RTO) for every critical system and disaster-recovery drills at least every six months. Each drill must run production from the alternate site for at least a full working day, and banks are told to aim for near-zero RPO and reconcile any lost data ([RBI Master Direction on IT governance, 2023](https://rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12562)). AI services add new stateful systems to protect, such as the vector databases behind retrieval-augmented generation ([CNCF](https://www.cncf.io/blog/2024/10/29/backup-and-recovery-for-vector-databases-on-kubernetes-using-kanister/)). They face the same trade-off: Milvus replicates to a standby cluster, and its docs warn that failover "may lose data that was written to the old primary but not yet replicated" ([Milvus CDC](https://milvus.io/docs/milvus_cdc_overview.md)). As databases move onto Kubernetes, these guarantees have to come from cluster-level replication and failover tools, and bugs in them show up as lost writes or stuck failovers during the drill or the real event.

**What students learn (technical)**

- RPO and RTO, and how to measure them instead of quoting them ([NIST SP 800-34](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final))
- Asynchronous replication between clusters: storage-level volume replication ([csi-addons replication spec](https://github.com/csi-addons/spec/tree/main/replication)), periodic snapshot transfer ([VolSync](https://volsync.readthedocs.io/en/stable/)), and database-level log shipping ([CloudNativePG replica clusters](https://cloudnative-pg.io/documentation/current/replica_cluster/)), and the data-loss window each one leaves
- Failover, relocate and failback as state machines spread over a hub and two clusters, and making each step safe to repeat after a crash ([Ramen DRPlacementControl](https://github.com/RamenDR/ramen/blob/main/docs/drpc-crd.md), [VolumeReplicationGroup](https://github.com/RamenDR/ramen/blob/main/docs/vrg-crd.md))
- Split brain and fencing: why the old primary must be cut off before the new one takes writes ([NetworkFence](https://github.com/csi-addons/kubernetes-csi-addons/blob/main/docs/networkfence.md))
- Multi-cluster placement with [Open Cluster Management](https://open-cluster-management.io/docs/concepts/content-placement/placement/)
- Fault injection and checking that no acknowledged write was lost

**Track A: open source (Ramen)**

- *Work area, not a fixed issue list.* The area is growing:
  - Ramen issues and pull requests (excluding bots) went from 144 (May–Jul 2026) to 209 (Aug–Oct), and issues alone from 30 to 50.
  - VolSync, which Ramen uses for snapshot-based replication, went from 73 to 100.
  - Pick issues in week 1. On 2026-11-21, 277 of 366 open Ramen issues had no assignee.
- *Example open, unassigned issues (2026-11-21):* [#2808 failover and relocate do not re-create the volume replication object or its PVC finalizer](https://github.com/RamenDR/ramen/issues/2808) · [#2206 failover and relocate do not finish when VolSync uses snapshot copies](https://github.com/RamenDR/ramen/issues/2206) · [#2839 the peer-ready condition is not updated when the secondary cluster fails in steady state](https://github.com/RamenDR/ramen/issues/2839) · [#2554 no warning when protected volumes use the Retain reclaim policy](https://github.com/RamenDR/ramen/issues/2554) · [#2521 DR testing without pausing replication](https://github.com/RamenDR/ramen/issues/2521)
- *Work:* reproduce two or three failover bugs in Ramen's test environment, fix them with unit and end-to-end tests, and add a test that crashes the hub or a cluster partway through failover.
- *Deliverables:* merged fixes and tests; RPO and RTO for each replication method under database load.

**Track B: self-contained**

- On two [kind](https://kind.sigs.k8s.io/) clusters, replicate a PostgreSQL database to the second cluster two ways: database log shipping (CloudNativePG replica cluster) and volume snapshot transfer (VolSync rsync).
- Build a small failover controller in Go: detect loss of the primary cluster, fence it, promote the replica, and redirect clients; then fail back.
- Run a client that writes numbered, acknowledged records under [pgbench](https://www.postgresql.org/docs/current/pgbench.html) load. Kill or partition the primary cluster at random moments with [Chaos Mesh](https://github.com/chaos-mesh/chaos-mesh) or Docker network disconnects, and check after each failover which acknowledged records are missing (RPO), how long writes were refused (RTO), and whether both sides ever accepted writes.
- *Deliverables:* the controller and checker with tests; RPO and RTO distributions for each replication method and failure; a list of split-brain or data-loss cases found.

**Timeline**

1. Month 1: bring up Ramen's test environment (Track A) or two kind clusters with CloudNativePG and VolSync (Track B); run a database under load; do one manual failover and failback.
2. Month 2: reproduce chosen issues (Track A) or build replication for both methods and the write checker (Track B).
3. Month 3: fix the first issues with tests (Track A) or build the failover controller with fencing (Track B).
4. Month 4: further fixes and a crash-during-failover test (Track A) or failback and re-protection (Track B).
5. Month 5: run failure drills and measure RPO and RTO under load for each replication method.
6. Month 6: respond to review; write up.

**Industry benchmark.** RPO and RTO as defined in [NIST SP 800-34](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final), measured under [pgbench](https://www.postgresql.org/docs/current/pgbench.html) or [YCSB](https://github.com/brianfrankcooper/YCSB) load; the RBI drill standard (switch to the DR site and run there for a full working day, near-zero RPO for critical systems); [Ramen's end-to-end tests](https://github.com/RamenDR/ramen/tree/main/e2e); loss of acknowledged writes checked from client histories, in the style of [Elle](https://github.com/jepsen-io/elle).

**Team.** One student owns replication, one failover, fencing and failback, and one fault injection and measurement. About 15–20 hours a week each.

**Who's hiring**

- *US:* [Rubrik](https://www.rubrik.com/company/careers/departments/job.8335812?gh_jid=8335812), [Everpure](https://job-boards.greenhouse.io/purestorage/jobs/8113513)
- *India:* [Everpure](https://job-boards.greenhouse.io/purestorage/jobs/8317409), [Rubrik](https://www.rubrik.com/company/careers/departments/job.8327940?gh_jid=8327940), [Druva](https://www.druva.com/why-druva/explore/careers/jobs/8814695002/?gh_jid=8814695002)
- *Indian startups in this area:* [MeshDefend](https://indianstartupnews.com/funding/bengaluru-based-meshdefend-raises-23-million-from-kalaari-capital-others-10626680)
- *Job listings, November 2026:* Kubernetes: US 10,104, India 22,948; site reliability engineer: US 2,107, India up to 13,112; distributed systems: US 5,617, India up to 29,100 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: distributed systems 4.2% → 5.5% and Postgres 14.3% → 18.6% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for disaster-recovery, data-protection, Kubernetes storage and site-reliability roles. Barrier: medium-high.
