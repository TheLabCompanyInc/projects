# CPU affinity and NUMA-aware placement of agent workers

**12 weeks · Linux machine with KVM; a machine with two or more NUMA nodes for the final measurements.** A server with several memory nodes (NUMA) gives each CPU fast access to its own memory and slower access to memory attached to another node. When many small agent workers share a server, which cores and which memory node each one gets changes its throughput and tail latency. On Kubernetes, placement is decided by the kubelet's resource managers and, increasingly, by resource-policy plugins that hook into the container runtime. Fix placement bugs in the open-source NRI resource-policy plugins and measure throughput and p95 latency under different placements. Two tracks: an open-source track in NRI Plugins and a self-contained track that needs no upstream merge.

**Difficulty: Intermediate**

**Skills to start:** Go or C, Linux, threads and processes, CPU cache and memory basics, Kubernetes basics (pods, resource requests and limits).

**Why it is worth solving.** Kubernetes treats CPU and memory locality as a core node feature: the [CPU Manager](https://kubernetes.io/docs/tasks/administer-cluster/cpu-management-policies/) (stable since v1.26) gives containers exclusive cores, the [Topology Manager](https://kubernetes.io/docs/tasks/administer-cluster/topology-manager/) (stable since v1.27) aligns CPUs, memory and devices to one NUMA node, and the [Memory Manager](https://kubernetes.io/docs/tasks/administer-cluster/memory-manager/) (stable since v1.32) reserves memory per NUMA node. The Topology Manager documentation notes that these optimizations "are handled by a disjoint set of components". Container runtimes now offer a plugin interface for placement policy, [NRI](https://github.com/containerd/nri); containerd enables it by default ([containerd NRI](https://github.com/containerd/containerd/blob/main/docs/NRI.md)), and [NRI Plugins](https://github.com/containers/nri-plugins) provides topology-aware and balloons policies that pin containers to CPUs and memory nodes. Agent workloads make the problem harder: projects such as Kubernetes [agent-sandbox](https://github.com/kubernetes-sigs/agent-sandbox) run many isolated, long-lived agent pods on each node, so placement decisions are made often and for small, bursty workers.

**What students learn (technical)**

- NUMA topology: nodes, sockets, caches and SMT siblings, and local versus remote memory access ([kernel NUMA docs](https://docs.kernel.org/mm/numa.html))
- CPU affinity and memory policy: [sched_setaffinity](https://man7.org/linux/man-pages/man2/sched_setaffinity.2.html), [set_mempolicy](https://man7.org/linux/man-pages/man2/set_mempolicy.2.html), [mbind](https://man7.org/linux/man-pages/man2/mbind.2.html) and [numactl](https://man7.org/linux/man-pages/man8/numactl.8.html)
- cgroup v2 cpusets and how a container's CPUs and memory nodes are confined ([cgroup v2](https://docs.kernel.org/admin-guide/cgroup-v2.html))
- The Kubernetes resource model: QoS classes, exclusive versus shared CPU pools, and topology alignment policies ([resource management](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/))
- Placement algorithms: scoring pools at different topology levels, fragmentation, and balancing exclusive and shared workloads ([topology-aware policy](https://containers.github.io/nri-plugins/stable/docs/resource-policy/policy/topology-aware.html), [balloons policy](https://containers.github.io/nri-plugins/stable/docs/resource-policy/policy/balloons.html))
- Container runtime lifecycle hooks and how a plugin changes a container before it starts ([NRI](https://github.com/containerd/nri))
- Measuring throughput and tail latency correctly, and using hardware counters to show remote memory traffic

**Track A: open source (NRI Plugins)**

- *Work area, not a fixed issue list.* NRI Plugins is growing: issues and pull requests not written by bots went from 61 (May–Jul 2026) to 148 (Aug–Oct), while issues alone stayed at 6 per quarter. 19 open issues had no assignee on 2026-11-21. The issues below are examples; pick and announce yours in week 1.
- *Example open, unassigned issues (2026-11-21):* [#670 topology-aware ignores CPU limits when scoring pools that are too small](https://github.com/containers/nri-plugins/issues/670) · [#746 balloons synchronization exceeds the runtime timeout with 100 containers](https://github.com/containers/nri-plugins/issues/746) · [#801 PodResources fallback never runs, so device locality hints are lost](https://github.com/containers/nri-plugins/issues/801) · [#210 allocate balloon CPUs without holes in the numbering](https://github.com/containers/nri-plugins/issues/210) · [#553 one reserved balloon per socket](https://github.com/containers/nri-plugins/issues/553)
- *Alternate:* NRI Plugins has a small pool (19 open, unassigned issues and about 2 new issues a month). If the team runs short, move to [sched_ext](https://github.com/sched-ext/scx), the Linux framework for CPU schedulers written as BPF programs: 173 issues and pull requests in May–Jul 2026 against 232 in Aug–Oct, 184 pull requests merged in Aug–Oct, and 39 open issues with no assignee on 2026-11-21. Scheduling policies there decide which cores each worker thread runs on, the same placement question at the kernel level.
- *Work:* reproduce two or three issues with the [end-to-end tests](https://github.com/containers/nri-plugins/blob/main/test/e2e/README.md), which boot Kubernetes in QEMU virtual machines with emulated NUMA topologies. Fix them with new e2e tests, then measure placement quality before and after on real hardware.
- *Deliverables:* merged fixes with tests; before-and-after placement and latency measurements.

**Track B: self-contained**

- Build a scheduler that assigns mock agent workers to CPU cores and NUMA nodes, using CPU affinity, memory policy and cgroup v2 cpusets. Drive it with memory-intensive test workloads.
- Compare three modes: default Linux placement, CPU-pinned placement, and NUMA-local placement (CPU and memory on the same node). Repeat with the machine lightly and heavily loaded.
- *Deliverables:* the scheduler with tests; a reproducible benchmark script; throughput and p95 latency for all three modes, with `perf` counters showing remote memory access.

**Hardware.** A laptop has one NUMA node (check with `numactl --hardware`). Develop on a laptop or workstation: the Track A e2e virtual machines, Linux's `numa=fake=` boot option, or a QEMU virtual machine with several virtual NUMA nodes all show a multi-node topology, but memory is equally fast everywhere. Final measurements need real hardware: a two-socket node on a college cluster, [CloudLab](https://www.cloudlab.us/), [Chameleon](https://www.chameleoncloud.org/) or an [ACCESS](https://allocations.access-ci.org/project-types) Explore allocation in the US, a [National Supercomputing Mission](https://nsmindia.in/) system in India through a faculty project, the largest or "metal" size of a cloud instance family, or a single-socket AMD EPYC set to NPS2 or NPS4.

**Timeline**

1. Weeks 1–2: map a machine's cores and NUMA nodes with [hwloc](https://github.com/open-mpi/hwloc); run STREAM on each node and across nodes; run the NRI Plugins e2e suite (Track A) or a pinned hello-world worker (Track B).
2. Weeks 3–5: reproduce chosen issues (Track A) or build the mock workers, the workload and default-placement measurements (Track B).
3. Weeks 6–9: fix issues with tests (Track A) or add CPU-pinned and NUMA-local placement (Track B).
4. Weeks 10–11: measure on real NUMA hardware; repeat every run and confirm the results are reproducible.
5. Week 12: write up.

**Industry benchmark.** [STREAM](https://www.cs.virginia.edu/stream/) memory bandwidth, local versus remote, on each NUMA node; tail latency measured with the [TailBench](http://tailbench.csail.mit.edu/) methodology (p95 and p99 at fixed offered load, recorded with [HdrHistogram](https://github.com/HdrHistogram/HdrHistogram)); for Track A, the NRI Plugins [e2e suite](https://github.com/containers/nri-plugins/tree/main/test/e2e) passing before and after each fix.

**Team.** One student owns the test environment and hardware runs, one the fixes or the scheduler, and one measurement and analysis. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Cloudflare](https://boards.greenhouse.io/cloudflare/jobs/8401122), [CoreWeave](https://job-boards.greenhouse.io/coreweave/jobs/4730626006)
- *India:* [Everpure](https://job-boards.greenhouse.io/purestorage/jobs/8280658), [Harness](https://job-boards.greenhouse.io/harnessinc/jobs/5278974007)
- *Indian startups in this area:* [Sarvam](https://jobs.ashbyhq.com/sarvam/e1dd678f-6e25-48b4-82d8-a1a7d10a78d6), [Neysa](https://entrackr.com/news/gen-ai-startup-neysa-turns-unicorn-after-blackstone-led-12-bn-funding-11109995)
- *Job listings, November 2026:* Kubernetes: US 10,104, India 22,948; distributed systems: US 5,617, India up to 29,100 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: AI agents 10.6% → 20.3% and Linux kernel 1.1% → 1.4% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for performance-engineering, Kubernetes node and infrastructure roles. Barrier: medium (access to a NUMA machine for final runs).
