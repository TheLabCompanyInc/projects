# Scheduling large AI jobs on Kubernetes: gang scheduling and topology-aware placement

**12 weeks · laptop.** Training and serving large AI models needs many GPU machines working as one job: either every machine starts together or none does (gang scheduling), and machines that talk to each other a lot should sit close together in the network (topology-aware placement). Kubernetes adds these through Kueue and LeaderWorkerSet. Fix scheduling bugs in them and measure how well jobs are placed at cluster scale, using simulated nodes. Two tracks: an open-source track in Kueue and LeaderWorkerSet, and a self-contained track that needs no upstream merge.

**Difficulty: Intermediate**

**Skills to start:** Go, Kubernetes basics, basic algorithms (queues, greedy and bin-packing heuristics).

**Why it is worth solving.** GPU clusters are expensive, and a job that waits, starts half its machines, or lands across a slow network link wastes them. Anthropic's Kubernetes Platform team describes the work directly: "We own the scheduler and extend it to place topology-sensitive ML workloads across thousands of accelerators" ([posting](https://jobs.accel.com/companies/anthropic/jobs/82940657-senior-staff-software-engineer-kubernetes-platform)). Kueue is the Kubernetes project's standard for queueing and placing batch and AI jobs, including [topology-aware scheduling](https://kueue.sigs.k8s.io/docs/concepts/topology_aware_scheduling/), and [LeaderWorkerSet](https://github.com/kubernetes-sigs/lws) runs groups of pods as one unit for multi-machine training and inference.

**What students learn (technical)**

- Gang scheduling: all-or-nothing admission, and how partial starts deadlock a cluster
- Topology-aware placement: racks, network blocks and accelerator interconnects, and why placement changes training speed
- Fair sharing and preemption between teams with quotas, and how preemption choices go wrong
- Elastic jobs that grow and shrink, and multi-cluster dispatch
- Kubernetes controllers, custom resources and the scheduling cycle
- Measuring a scheduler: queueing delay, utilization, fragmentation and scheduling throughput

**Track A: open source (Kueue and LeaderWorkerSet)**

- *Work area, not a fixed issue list.* This is one of the fastest-growing areas in Kubernetes: Kueue issues and pull requests went from 2,832 (May–Jul 2026) to 4,396 (Aug–Oct), and LeaderWorkerSet from 118 to 315. Pick issues in week 1; Kueue had 84 open, unassigned issues filed since mid-September.
- *Example open, unassigned issues (2026-11-21):* [Kueue #19247 elastic scale-up stalls when its count drops below the minimum](https://github.com/kubernetes-sigs/kueue/issues/19247) · [Kueue #19215 a device check rejects a job because of an error on another node](https://github.com/kubernetes-sigs/kueue/issues/19215) · [Kueue #19105 multi-cluster scale-up grants diverge between manager and worker](https://github.com/kubernetes-sigs/kueue/issues/19105) · [Kueue #19016 fair-sharing preemption picks an unstable victim](https://github.com/kubernetes-sigs/kueue/issues/19016) · [LeaderWorkerSet #1327 exclusive placement is silently skipped](https://github.com/kubernetes-sigs/lws/issues/1327)
- *Work:* fix three to five scheduling bugs with tests; measure the effect with Kueue's [performance tests](https://github.com/kubernetes-sigs/kueue/tree/main/test/performance).
- *Deliverables:* merged fixes; before-and-after scheduling measurements.

**Track B: self-contained**

- Build a scheduler simulator: replay a public GPU-cluster trace ([Alibaba cluster-trace-gpu-v2025](https://github.com/alibaba/clusterdata/tree/master/cluster-trace-gpu-v2025)) onto thousands of simulated GPU nodes in a rack-and-switch topology.
- Implement and compare placement policies: first fit, gang-aware best fit, and topology-aware packing, with and without preemption.
- *Deliverables:* the simulator with tests; a comparison of policies on the trace.

**Timeline**

1. Weeks 1–2: run Kueue and LeaderWorkerSet on a local cluster; submit gang and topology-aware jobs.
2. Weeks 3–5: reproduce two issues (Track A) or load the trace and build the simulator (Track B).
3. Weeks 6–9: fix bugs with tests (Track A) or implement and tune policies (Track B).
4. Weeks 10–11: measure at scale with simulated nodes.
5. Week 12: write up.

**Industry benchmark.** Kueue's performance tests (scheduling throughput and admission latency at scale); queueing delay, GPU utilization and fragmentation on the Alibaba GPU trace, the standard public trace for GPU-cluster scheduling studies.

**Team.** One student owns the cluster and test setup, one the fixes or the policies, and one measurement. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Anthropic](https://jobs.accel.com/companies/anthropic/jobs/82940657-senior-staff-software-engineer-kubernetes-platform)
- *India:* [Databricks](https://databricks.com/company/careers/open-positions/job?gh_jid=8829029002), [Red Hat](https://builtin.com/job/software-engineer-rhacm-golang-kubernetes-openshift/9622256)
- *Indian startups in this area:* [Neysa](https://entrackr.com/news/gen-ai-startup-neysa-turns-unicorn-after-blackstone-led-12-bn-funding-11109995), [Yotta](https://inc42.com/features/how-yotta-is-building-its-ai-infra-playbook-to-serve-global-enterprises/), [TrueFoundry](https://wellfound.com/company/truefoundry)
- *Job listings, November 2026:* Kubernetes: US 10,104, India 22,948; GPU cluster: US 70, India up to 3,172; distributed systems: US 5,617, India up to 29,100 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: CUDA and GPU 1.8% → 2.7% and distributed systems 4.2% → 5.5% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Paper potential: Yes (workshop).** Topology-aware gang scheduling evaluated on a recent public GPU-cluster trace, with policies checked against a production scheduler, is publishable systems work.

**Job fit.** High for Kubernetes platform, AI-infrastructure and scheduling roles. Barrier: medium.
