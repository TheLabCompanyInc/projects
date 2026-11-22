# Kubernetes node lifecycle: autoscaling and safe disruption with Karpenter

**12 weeks · laptop.** A Kubernetes cluster keeps adding and removing machines (nodes). It adds them when work arrives, removes them when they sit idle, and replaces them when their software is out of date. Each removal has to move running applications without taking them down. Karpenter is the open-source controller that makes these decisions. Fix correctness bugs in how it chooses, drains and replaces nodes, and measure cost and availability before and after. Two tracks: an open-source track in Karpenter and a self-contained track that needs no upstream merge.

**Difficulty: Intermediate**

**Skills to start:** Go, Kubernetes basics (pods, deployments), basic algorithms (sorting, greedy heuristics).

**Why it is worth solving.** Kubernetes ships a new minor release about three times a year, and each gets about a year of patch support ([releases](https://kubernetes.io/releases/)). So every node in every cluster has to be replaced on a regular schedule, and capacity has to follow demand to keep cost down. Karpenter does this for a growing part of the industry. Amazon's [EKS Auto Mode](https://docs.aws.amazon.com/eks/latest/userguide/automode.html) and Azure's [AKS Node Auto Provisioning](https://learn.microsoft.com/en-us/azure/aks/node-autoprovision) are built on it, and more than a dozen cloud providers ship implementations ([README](https://github.com/kubernetes-sigs/karpenter)). Karpenter also provisions GPU and other accelerator nodes ([scheduling](https://karpenter.sh/docs/concepts/scheduling/)), where a disruption can kill a training run. EKS Auto Mode, for example, drains nodes in a reserved GPU block 10 minutes before they are terminated, so training jobs have to checkpoint in that window ([AWS](https://docs.aws.amazon.com/eks/latest/userguide/auto-accelerated.html)). The hard part is safety. Consolidation, drift replacement and expiry must respect [disruption budgets](https://kubernetes.io/docs/concepts/workloads/pods/disruptions/) and never leave pods without somewhere to run.

**What students learn (technical)**

- Bin packing and scheduling simulation: how Karpenter predicts where pods will land before it launches or removes a node ([scheduling](https://karpenter.sh/docs/concepts/scheduling/))
- Disruption methods (consolidation, drift, expiry, repair) and the trade-off between cost and availability ([disruption](https://karpenter.sh/docs/concepts/disruption/))
- Pod disruption budgets, the [Eviction API](https://kubernetes.io/docs/concepts/scheduling-eviction/api-eviction/), termination grace periods and draining nodes
- Constraints: node affinity, topology spread across zones, taints and tolerations
- Controllers and reconciliation loops, and testing them with simulated nodes ([KWOK](https://github.com/kubernetes-sigs/kwok))
- Measuring pod startup latency, disruption events and node-hours at scale

**Track A: open source (Karpenter)**

- *Work area, not a fixed issue list.* Karpenter is growing. Issues and pull requests not written by bots went from 191 (May–Jul 2026) to 313 (Aug–Oct), and issues alone from 56 to 74. 158 open issues had no assignee on 2026-11-21. Issues get claimed quickly, so pick and announce yours in week 1.
- *Example open, unassigned issues (2026-11-21):* [#3414 drift drops eviction-blocked pods from its scheduling simulation](https://github.com/kubernetes-sigs/karpenter/issues/3414) · [#3503 pod annotation to block consolidation but allow drift and expiry](https://github.com/kubernetes-sigs/karpenter/issues/3503) · [#3583 spread static node pools across zones](https://github.com/kubernetes-sigs/karpenter/issues/3583) · [#3331 expose where capacity-buffer placeholder pods are placed](https://github.com/kubernetes-sigs/karpenter/issues/3331) · [#3290 support node lifecycle conditions](https://github.com/kubernetes-sigs/karpenter/issues/3290)
- *Work:* reproduce two or three issues on kind with the [KWOK provider](https://github.com/kubernetes-sigs/karpenter/tree/main/kwok), fix them with tests, and measure disruption behaviour before and after.
- *Deliverables:* merged fixes with tests; before-and-after measurements.

**Track B: self-contained**

- Build a small node autoscaler in Go against a kind cluster with KWOK nodes. It should launch nodes for pending pods, consolidate underused nodes, and replace out-of-date nodes, while respecting disruption budgets and topology spread.
- Replay a public cluster trace ([Google](https://github.com/google/cluster-data) or [Alibaba](https://github.com/alibaba/clusterdata)) and compare a greedy consolidation policy with an optimal packing computed offline.
- *Deliverables:* the autoscaler with tests; a report on node-hours, budget violations and pod startup latency for each policy.

**Timeline**

1. Weeks 1–2: run Karpenter with the KWOK provider on kind ([development guide](https://karpenter.sh/docs/contributing/development-guide/)); trigger consolidation and drift and read the logs; land one small fix.
2. Weeks 3–5: reproduce chosen issues (Track A) or build provisioning and the scheduling simulation (Track B).
3. Weeks 6–9: fix issues with tests (Track A) or add consolidation, drift and budget handling (Track B).
4. Weeks 10–11: measure at scale with simulated nodes.
5. Week 12: write up.

**Industry benchmark.** Kubernetes' [pod startup latency SLO](https://github.com/kubernetes/community/blob/master/sig-scalability/slos/slos.md) (99th percentile at most 5 seconds for stateless pods), measured with [ClusterLoader2](https://github.com/kubernetes/perf-tests/tree/master/clusterloader2) on KWOK nodes; zero disruption-budget violations; node-hours for the same workload; Karpenter's own [disruption and performance suites](https://github.com/kubernetes-sigs/karpenter/tree/main/test/suites).

**Team.** One student owns the cluster setup and scale testing, one the fixes or the autoscaler, and one measurement and trace replay. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Perplexity](https://jobs.ashbyhq.com/Perplexity/5fe2b80d-9d59-42bb-90e6-9a0b78d7d403), [Affirm](https://job-boards.greenhouse.io/affirm/jobs/8057948003)
- *India:* [Okta](https://job-boards.greenhouse.io/okta/jobs/8102369), [Zscaler](https://job-boards.greenhouse.io/zscaler/jobs/5278563007)
- *Indian startups in this area:* [NudgeBee](https://www.thesaasnews.com/news/nudgebee-raises-3-million-in-seed-funding/), [TrueFoundry](https://entrackr.com/news/peak-xv-backed-truefoundry-secures-19-mn-in-series-a-funding-8697254)
- *Job listings, November 2026:* Kubernetes: US 10,104, India 22,948; site reliability engineer: US 2,107, India up to 13,112; platform engineer: US 751, India up to 24,696; distributed systems: US 5,617, India up to 29,100 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: DevOps 8.2% → 9.1% and CUDA and GPU 1.8% → 2.7% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Paper potential: Yes (workshop).** How far greedy consolidation sits from optimal packing on public cluster traces, measured as both node-hours and budget violations, is an open, measurable question that suits a cloud-systems workshop.

**Job fit.** High for Kubernetes platform, site reliability and infrastructure-cost roles. Barrier: medium.
