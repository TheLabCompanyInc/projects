# Open-source distributed systems and infrastructure projects: student guide

As of 2026-10-31

Each issue link is labeled **Direct** (part of the project work), **Related** (the same code or tool the project uses) or **Starter** (a first contribution to that codebase).

This guide contains twelve open-source project specifications for teams of three students. Each project contributes code, tests or published analysis to a major infrastructure project, such as etcd, Ceph, Kubernetes, KubeVirt, Cluster API, Velero, sos, QEMU or the Linux kernel. Each is measured on a recognized industry benchmark. The projects match the distributed-storage, virtualization and Kubernetes roles that Nutanix hires for in Bengaluru and Pune. Nine projects run for 12 weeks and three run for 6 months. Only project 12 needs a GPU, and a gaming GPU is enough.

## The problem worth solving

Enterprise infrastructure depends on distributed systems that must not lose data, and companies are hiring engineers who can build and debug them.

- **What Nutanix builds.** Nutanix's architecture reference describes its storage fabric ([Nutanix Bible](https://www.nutanixbible.com/4g-book-of-aos-data-io-path.html)):
  - an IO path that stages writes in an OpLog and stores data in an Extent Store;
  - metadata kept strictly consistent with Paxos, and configuration kept in ZooKeeper;
  - data protected by replication across fault domains ([resilience](https://www.nutanixbible.com/4i-book-of-aos-data-resilience-and-ha.html));
  - erasure coding, compression and deduplication for efficiency ([data efficiency](https://www.nutanixbible.com/4h-book-of-aos-data-efficiency.html));
  - VMs running on AHV, Nutanix's hypervisor, which is built on Linux, QEMU and KVM ([AHV](https://www.nutanixbible.com/5a-book-of-ahv-architecture.html)).
- **What its India roles ask for.**
  - The Core Data Path team in Bengaluru asks for C++ and work on "IO path design, data placement, resiliency, healing, performance, dedupe, compression, encryption" ([Member of Technical Staff 4 (MTS 4) posting](https://careers.blumbergcapital.com/companies/nutanix/jobs/83881983-member-of-technical-staff-4-core-data-path)).
  - An entry-level role (0–3 years, Bengaluru) asks for Go, Java or Python, Linux internals, Kubernetes, distributed systems, and exposure to storage, networking or virtualization such as KVM ([MTS posting](https://careers.blumbergcapital.com/companies/nutanix/jobs/78622808-member-of-technical-staff)).
  - Its job board also lists MTS 2 roles in Go, gRPC and distributed systems; Nutanix Kubernetes Platform (NKP) roles; and software development engineer in test (SDET) roles in Python automation across virtualization, storage and Kubernetes ([Jobvite listings](https://jobs.jobvite.com/nutanix/job/oONPAfwK)).
- **The same skills are hired elsewhere.**
  - Anthropic runs "some of the largest Kubernetes clusters in the industry" and hires engineers to scale the control plane, including etcd, and to build scheduling features such as gang scheduling, topology awareness and preemption ([posting](https://jobs.accel.com/companies/anthropic/jobs/82940657-senior-staff-software-engineer-kubernetes-platform)).
  - NVIDIA's Bengaluru Compute Platform site reliability engineering (SRE) role asks for GPU-enabled Kubernetes and KubeVirt clusters ([posting](https://jobs.anitab.org/companies/nvidia/jobs/93480241-senior-staff-site-reliability-engineer-compute-platform)).
- **Why open source.** Merged pull requests in these projects are public proof of skill, reviewed by the projects' own maintainers.

## At a glance

| Project | Duration | Difficulty | Hardware | Language | Industry benchmark |
| --- | --- | --- | --- | --- | --- |
| 1. etcd robustness testing | 12 weeks | Intermediate | Laptop | Go | etcd robustness suite (linearizability) |
| 2. Ceph Crimson OSD contributions | 12 weeks | Advanced | Linux machine | C++ | Ceph Benchmarking Tool, fio |
| 3. Kubernetes scalability testing | 12 weeks | Intermediate | Laptop | Go | Kubernetes scalability SLOs, ClusterLoader2 |
| 4. CSI snapshots and Velero data protection | 12 weeks | Intermediate | Laptop | Go | Kubernetes CSI end-to-end test suite |
| 5. Cluster lifecycle with Cluster API | 12 weeks | Intermediate | Laptop | Go | CNCF conformance (Sonobuoy) |
| 6. KubeVirt live migration | 12 weeks | Advanced | Linux host with KVM | Go | KubeVirt performance tests |
| 7. Fault-injection testing for Ceph | 12 weeks | Beginner to intermediate | Linux machine | Python | fio under failure; teuthology |
| 8. Virtualization and networking fault diagnosis | 12 weeks | Beginner to intermediate | Linux host with KVM | Python, bpftrace | iperf3; diagnosis accuracy |
| 9. Jepsen analysis of a distributed database | 6 months | Advanced | Laptop or five small cloud VMs | Clojure | Jepsen and Elle |
| 10. Cross-cluster disaster recovery with Velero | 6 months | Advanced | Laptop | Go | RPO and RTO under YCSB load |
| 11. Reboot-free hypervisor updates and faster live migration | 6 months | Advanced | Linux host with KVM | C | kvm-unit-tests, kselftest, migration downtime |
| 12. GPU scheduling and sharing on Kubernetes for AI inference | 12 weeks | Intermediate | One gaming GPU or a cloud GPU | Go, Python | inference-perf latency and throughput; GPU utilization |

## Hardware requirements

- **Laptop (1, 3, 4, 5, 10):** Kubernetes runs locally in [kind](https://kind.sigs.k8s.io/). [KWOK](https://github.com/kubernetes-sigs/kwok) simulates thousands of nodes on one machine.
- **Linux machine (2, 7):** Ceph's `vstart.sh` deploys a full development cluster on one machine ([Ceph dev cluster](https://docs.ceph.com/en/latest/dev/dev_cluster_deployment/)).
- **Linux host with KVM (6, 8, 11):** real VMs need hardware virtualization; project 11 also needs a spare machine or cloud VM whose kernel can be replaced and rebooted.
- **Project 9:** a laptop runs Jepsen nodes in containers. Five small cloud VMs make network faults realistic.
- **GPU:** only project 12, which runs on one gaming GPU (GeForce RTX, 8 GB or more) or a cloud GPU.

## Getting started

- **Read the architecture.** Each team reads the [Nutanix Bible](https://www.nutanixbible.com/4-book-of-aos.html) chapters on the IO path, data efficiency and resilience in week 1.
- **Land one small fix early.** Each teammate aims to land one small fix in the first three weeks. At the time of writing:
  - etcd had 19 open robustness issues and 18 "help wanted" issues;
  - KubeVirt had 10 "good-first-issue" issues and 67 open issues about migration;
  - Cluster API had 103 "help wanted" issues;
  - Kubernetes perf-tests had 55 open issues.
- **Talk to maintainers first.** Comment on the issue or join the project's community meeting before writing code, so that a maintainer expects the pull request.

### Project 1 — etcd robustness testing

**12 weeks · laptop.** Extend etcd's robustness test suite with new failure scenarios, and fix the bugs those scenarios find.

**Difficulty:** Intermediate · **Skills to start:** Go, Linux, Git, consensus and linearizability basics.

**Why it is worth solving.** etcd stores all Kubernetes cluster state, so a correctness bug in etcd can corrupt any cluster. Its robustness suite injects failures through failpoints and checks results against a linearizability model ([robustness tests](https://github.com/etcd-io/etcd/tree/main/tests/robustness)). Jepsen has previously found consistency issues in etcd ([Jepsen etcd 3.4.3](https://jepsen.io/analyses/etcd-3.4.3)). The work matches Nutanix's need for consistent metadata services and Anthropic's need to scale etcd in large clusters.

**Hardware and tools**

- A laptop
- Go, [etcd](https://github.com/etcd-io/etcd), [Porcupine](https://github.com/anishathalye/porcupine), [etcd benchmark guide](https://etcd.io/docs/v3.6/op-guide/performance/)

**Timeline**

1. Weeks 1–2: build etcd and run the robustness suite; land a small fix.
2. Weeks 3–5: study the failpoints and the linearizability model; choose open robustness issues.
3. Weeks 6–9: add new failure scenarios, such as network partitions during compaction or member changes.
4. Weeks 10–11: triage failures and fix or report them upstream.
5. Week 12: measure the effect of any fix with etcd's benchmark tool; write-up.

**Team.** Scenarios · triage and fixes · benchmarking and review. About 12–15 hours a week per student.

**Deliverables.** Merged robustness tests; bugs fixed or reported; before-and-after benchmark results.

**Codebase and possible PRs.** [etcd](https://github.com/etcd-io/etcd) · **Direct:** [#20622 add Watch variants to the traffic generator](https://github.com/etcd-io/etcd/issues/20622) · **Direct:** [#20623 add Keys and Count to the traffic generator](https://github.com/etcd-io/etcd/issues/20623) · **Direct:** [#20349 improve Watch revision-window coverage](https://github.com/etcd-io/etcd/issues/20349)

**Job fit.** High technical depth; strong for distributed-systems and Kubernetes control-plane roles. Barrier: medium.

### Project 2 — Ceph Crimson OSD contributions

**12 weeks · Linux machine.** Contribute to Crimson, Ceph's next-generation object storage daemon (OSD) built on the Seastar framework, and measure the effect of each change.

**Difficulty:** Advanced · **Skills to start:** Modern C++, Linux, async programming (Seastar), storage basics, CMake.

**Why it is worth solving.** Ceph is the leading open-source distributed storage system, and its C++ data path solves the same problems as Nutanix's Core Data Path: placement, replication, recovery and performance. Crimson runs on Seastar ([Crimson docs](https://docs.ceph.com/en/latest/dev/crimson/)), and many open pull requests in the Ceph repository concern Crimson. The design builds on [Ceph, OSDI 2006](https://www.usenix.org/conference/osdi-06/ceph-scalable-high-performance-distributed-file-system).

**Hardware and tools**

- A Linux machine with several cores and an SSD
- C++, [Ceph](https://github.com/ceph/ceph), [Seastar](https://github.com/scylladb/seastar), [Ceph Benchmarking Tool (CBT)](https://github.com/ceph/cbt), [fio](https://github.com/axboe/fio)

**Timeline**

1. Weeks 1–3: build Ceph and run a development cluster with Crimson; land a small fix.
2. Weeks 4–5: profile an IO path with CBT and fio; choose an open issue with maintainers.
3. Weeks 6–10: implement and test the change.
4. Weeks 11–12: benchmark before and after; upstream review; write-up.

**Team.** Feature work · tests · benchmarking. About 12–15 hours a week per student.

**Deliverables.** Merged Ceph pull requests; CBT and fio results before and after.

**Codebase and possible PRs.** [Ceph](https://github.com/ceph/ceph) · **Direct:** [Crimson issue tracker](https://tracker.ceph.com/projects/crimson/issues) · **Direct:** [open Crimson pull requests](https://github.com/ceph/ceph/pulls?q=is%3Aopen+is%3Apr+label%3Acrimson)

**Job fit.** Very high for Core Data Path and storage roles. Barrier: high (C++ and a large codebase).

### Project 3 — Kubernetes scalability testing

**12 weeks · laptop.** Simulate clusters of thousands of nodes with KWOK, run Kubernetes' official scalability tests, and contribute new tests or fixes to them.

**Difficulty:** Intermediate · **Skills to start:** Go, Kubernetes basics, kind, Prometheus, Linux.

**Why it is worth solving.** Kubernetes defines scalability service-level objectives (SLOs), such as the 99th-percentile latency of API calls ([SLOs](https://github.com/kubernetes/community/blob/master/sig-scalability/slos/slos.md)). It measures them with ClusterLoader2, "the official K8s scalability and performance testing framework" ([ClusterLoader2](https://github.com/kubernetes/perf-tests/tree/master/clusterloader2)). Anthropic runs some of the largest Kubernetes clusters in the industry and hires engineers to scale the control plane. The research basis is Google's [Borg](https://research.google/pubs/large-scale-cluster-management-at-google-with-borg/).

**Hardware and tools**

- A laptop
- Go, [ClusterLoader2](https://github.com/kubernetes/perf-tests/tree/master/clusterloader2), [KWOK](https://github.com/kubernetes-sigs/kwok), kind, Prometheus

**Timeline**

1. Weeks 1–2: run ClusterLoader2 against a KWOK-simulated cluster.
2. Weeks 3–5: measure API latency SLOs as node and pod counts grow.
3. Weeks 6–9: add a test for an untested scenario, such as many custom resources, and contribute it to perf-tests.
4. Weeks 10–11: find the first SLO that fails as scale grows, and explain why.
5. Week 12: write-up.

**Team.** Test setup · new tests · analysis. About 12–15 hours a week per student.

**Deliverables.** Merged perf-tests contributions; SLO results by cluster size; a bottleneck analysis.

**Codebase and possible PRs.** [perf-tests](https://github.com/kubernetes/perf-tests) · **Related:** [#4520 StatefulSet check fails with volume claims](https://github.com/kubernetes/perf-tests/issues/4520) · **Related:** [#4515 HA and restart metric distortions](https://github.com/kubernetes/perf-tests/issues/4515) · **Related:** [#4431 reduce 5,000-node test runtime](https://github.com/kubernetes/perf-tests/issues/4431)

**Job fit.** High for Kubernetes platform and large-scale infrastructure roles. Barrier: medium.

### Project 4 — CSI snapshots and Velero data protection

**12 weeks · laptop.** Contribute to Kubernetes volume-snapshot and backup tooling, and prove each change with the standard Kubernetes storage test suite.

**Difficulty:** Intermediate · **Skills to start:** Go, Kubernetes controllers and CRDs, kind, storage concepts.

**Why it is worth solving.** Stateful applications on Kubernetes need consistent backup and restore. The building blocks are [Container Storage Interface (CSI) volume snapshots](https://kubernetes.io/docs/concepts/storage/volume-snapshots/) ([external-snapshotter](https://github.com/kubernetes-csi/external-snapshotter), 20 open issues at the time of writing) and [Velero](https://github.com/velero-io/velero), which keeps a public roadmap ([Velero wiki](https://github.com/velero-io/velero/wiki)).

**Hardware and tools**

- A laptop with kind
- Go, [CSI hostpath driver](https://github.com/kubernetes-csi/csi-driver-host-path), external-snapshotter, Velero, [Kubernetes CSI end-to-end tests](https://github.com/kubernetes/kubernetes/tree/master/test/e2e/storage/external)

**Timeline**

1. Weeks 1–2: run the CSI hostpath driver and snapshots on kind; run the CSI end-to-end suite; land a small fix.
2. Weeks 3–5: choose open issues in external-snapshotter or Velero with maintainers.
3. Weeks 6–10: implement and test the changes, including failures such as a controller restart during a backup.
4. Weeks 11–12: pass the CSI end-to-end suite; respond to upstream review; write up the results.

**Team.** Snapshot work · Velero work · testing. About 12–15 hours a week per student.

**Deliverables.** Merged pull requests; passing CSI end-to-end results; restore-verification tests.

**Codebase and possible PRs.** [external-snapshotter](https://github.com/kubernetes-csi/external-snapshotter), [Velero](https://github.com/velero-io/velero) · **Related:** [#1522 group snapshot deletion fails permanently](https://github.com/kubernetes-csi/external-snapshotter/issues/1522) · **Related:** [#1519 stale group snapshot readiness](https://github.com/kubernetes-csi/external-snapshotter/issues/1519) · **Related:** [Velero #10688 group snapshot members leaked](https://github.com/velero-io/velero/issues/10688)

**Job fit.** High for Kubernetes data-services roles. Barrier: medium.

### Project 5 — Cluster lifecycle with Cluster API

**12 weeks · laptop.** Contribute to Cluster API, and show that clusters continue to pass the Kubernetes conformance tests and stay available through upgrades and scale-out.

**Difficulty:** Intermediate · **Skills to start:** Go, Kubernetes controllers and CRDs, Docker, kind.

**Why it is worth solving.** [Cluster API](https://cluster-api.sigs.k8s.io/) manages Kubernetes clusters declaratively, and Nutanix maintains its own provider for AHV ([CAPX](https://github.com/nutanix-cloud-native/cluster-api-provider-nutanix)). Cluster API had 103 "help wanted" issues at the time of writing. The benchmark is CNCF conformance ([k8s-conformance](https://github.com/cncf/k8s-conformance)), run with [Sonobuoy](https://github.com/vmware-tanzu/sonobuoy).

**Hardware and tools**

- A laptop; Cluster API's Docker provider runs clusters locally
- Go, [Cluster API](https://github.com/kubernetes-sigs/cluster-api), kind, Sonobuoy

**Timeline**

1. Weeks 1–2: run Cluster API with the Docker provider; land a small fix.
2. Weeks 3–5: automate rolling upgrades with a live workload and an availability probe.
3. Weeks 6–10: work on "help wanted" issues with maintainers.
4. Weeks 11–12: run conformance after upgrades; upstream review; write-up.

**Team.** Upgrade automation · upstream issues · conformance testing. About 12–15 hours a week per student.

**Deliverables.** Merged Cluster API pull requests; conformance results; workload availability during upgrades.

**Codebase and possible PRs.** [Cluster API](https://github.com/kubernetes-sigs/cluster-api) · **Starter:** [#14321 MachinePool deletion timeouts](https://github.com/kubernetes-sigs/cluster-api/issues/14321) · **Related:** [#13822 stale health-check condition after recovery](https://github.com/kubernetes-sigs/cluster-api/issues/13822) · **Starter:** [#13591 graceful Machine disruption](https://github.com/kubernetes-sigs/cluster-api/issues/13591)

**Job fit.** High for Kubernetes platform (NKP) roles. Barrier: medium.

### Project 6 — KubeVirt live migration

**12 weeks · Linux host with KVM.** Improve live migration of virtual machines in KubeVirt, and measure downtime under memory and disk load.

**Difficulty:** Advanced · **Skills to start:** Go, Kubernetes, Linux, KVM and libvirt basics.

**Why it is worth solving.** KubeVirt runs virtual machines on Kubernetes, which joins two areas Nutanix works in: KVM-based virtualization and Kubernetes. KubeVirt supports [live migration](https://kubevirt.io/user-guide/compute/live_migration/), had 67 open issues about migration at the time of writing, and has its own performance tests ([KubeVirt performance tests](https://github.com/kubevirt/kubevirt/tree/main/tests/performance)). The standard design is pre-copy live migration ([Clark et al., NSDI 2005](https://www.usenix.org/conference/nsdi-05/live-migration-virtual-machines)).

**Hardware and tools**

- A Linux machine or cloud VM with KVM
- Go, [KubeVirt](https://github.com/kubevirt/kubevirt), the KubeVirt performance tests

**Timeline**

1. Weeks 1–2: run KubeVirt locally; land a good-first-issue fix.
2. Weeks 3–5: measure migration downtime and total time under memory-heavy and disk-heavy load.
3. Weeks 6–10: fix one or two open migration issues.
4. Weeks 11–12: run the performance tests before and after; write-up.

**Team.** Measurement · fixes · tests. About 12–15 hours a week per student.

**Deliverables.** Merged KubeVirt pull requests; migration downtime results.

**Codebase and possible PRs.** [KubeVirt](https://github.com/kubevirt/kubevirt) · **Direct:** [#19694 containerDisk migration fails after 15 minutes](https://github.com/kubevirt/kubevirt/issues/19694) · **Direct:** [#17841 migration loses guest IPv6 address](https://github.com/kubevirt/kubevirt/issues/17841) · **Starter:** [#18020 flaky migration test](https://github.com/kubevirt/kubevirt/issues/18020)

**Job fit.** High for virtualization and Kubernetes roles. Barrier: medium-high.

### Project 7 — Fault-injection testing for Ceph

**12 weeks · Linux machine.** Build a Python test suite that runs IO load and an AI data workload (a vector database) against a Ceph cluster while injecting failures, checks that no data is lost, and reports bugs upstream.

**Difficulty:** Beginner to intermediate · **Skills to start:** Python, pytest, Linux, basic networking (tc).

**Why it is worth solving.** Nutanix hires software development engineers in test (SDETs) for Python automation across storage, virtualization and Kubernetes. Ceph's own integration tests run on [teuthology](https://github.com/ceph/teuthology), and the method follows [Jepsen](https://github.com/jepsen-io/jepsen): generate load, inject faults, then check the results. Nutanix's Pune test roles now cover AI/ML data pipelines and vector databases ([posting](https://careers.nutanix.com/en/jobs/32377/member-of-technical-staff-3-sdetqa-python-plus-kubernetes-4-6-years/)).

**Hardware and tools**

- A Linux machine
- Python, [pytest](https://docs.pytest.org/), [fio](https://github.com/axboe/fio), Ceph's `vstart.sh`, Linux traffic control for network faults
- [Milvus](https://github.com/milvus-io/milvus), a vector database, storing its data on Ceph's S3-compatible object gateway; [VectorDBBench](https://github.com/zilliztech/VectorDBBench) for load, recall and latency

**Timeline**

1. Weeks 1–2: run a Ceph development cluster and fio with data verification.
2. Weeks 3–5: build a pytest framework for load, verification and reporting.
3. Weeks 6–8: build a fault library: process kill, full disk, network partition and slow disk.
4. Weeks 9–10: run test campaigns and triage the failures, including Milvus under VectorDBBench load: check that recall and data survive each fault, and measure latency during recovery.
5. Weeks 11–12: report bugs upstream; contribute a test to teuthology if accepted; write-up.

**Team.** Framework · fault library · campaigns and triage. About 12–15 hours a week per student.

**Deliverables.** An open-source test suite; bug reports filed upstream; a campaign report with fio verification and VectorDBBench recall and latency under each fault.

**Codebase and possible PRs.** [Ceph](https://github.com/ceph/ceph), [teuthology](https://github.com/ceph/teuthology) · **Related:** [Crimson issue tracker](https://tracker.ceph.com/projects/crimson/issues) · **Starter:** [teuthology #2252 SSH reconnect failures](https://github.com/ceph/teuthology/issues/2252)

**Job fit.** High for SDET and quality-engineering roles. Barrier: low to medium; with project 8, it is one of the two easiest starting points among the twelve projects.

### Project 8 — Virtualization and networking fault diagnosis

**12 weeks · Linux host with KVM.** Build a lab of KVM virtual machines connected through Open vSwitch, inject realistic virtualization and network faults, diagnose each one with standard tools, and contribute the diagnostics upstream to the sos support-data tool.

**Difficulty:** Beginner to intermediate · **Skills to start:** Linux administration, L2/L3 networking and VLANs, Python, KVM basics.

**Why it is worth solving.** Nutanix's largest group of India engineering openings on LinkedIn is Systems Reliability Engineer roles: about 13 of 43 India postings at the time of writing. The Pune posting asks for "strong expertise in troubleshooting Virtualization (preferably VMware ESXi), Networking (layer 2/3), Linux Systems", and for working with developers to improve serviceability ([posting](https://in.linkedin.com/jobs/view/4478444487)). Nutanix's hypervisor uses Open vSwitch for all VM networking ([AHV](https://www.nutanixbible.com/5a-book-of-ahv-architecture.html)). Support engineers collect evidence with [sos](https://github.com/sosreport/sos), "an extensible, portable, support data collection tool".

**Hardware and tools**

- A Linux machine or cloud VM with KVM
- [libvirt](https://gitlab.com/libvirt/libvirt), QEMU/KVM, [Open vSwitch](https://github.com/openvswitch/ovs), [retis](https://github.com/retis-org/retis) for packet tracing, [bpftrace](https://github.com/bpftrace/bpftrace), [iperf3](https://github.com/esnet/iperf), [sos](https://github.com/sosreport/sos), Python

**Timeline**

1. Weeks 1–2: set up three VMs on two Open vSwitch bridges with VLANs and a bonded uplink; measure baseline iperf3 throughput and latency.
2. Weeks 3–5: build a fault library: MTU mismatch, VLAN misconfiguration, bond failover, ARP and routing errors, packet loss and delay, a full disk and a memory-starved VM.
3. Weeks 6–8: write a diagnosis runbook for each fault using retis, bpftrace and Open vSwitch tools; measure time to diagnose.
4. Weeks 9–10: automate evidence collection and contribute sos plugin improvements upstream.
5. Weeks 11–12: run a blind test in which one teammate injects faults and the others diagnose them; write up the results.

**Team.** Lab and faults · diagnosis and runbooks · tooling and upstream work. About 12–15 hours a week per student.

**Deliverables.** A reproducible fault lab; runbooks; merged sos contributions; blind-test diagnosis results.

**Codebase and possible PRs.** [sos](https://github.com/sosreport/sos) · **Related:** [#2696 fix the OVN database schema path](https://github.com/sosreport/sos/issues/2696) · **Related:** [open sos issues](https://github.com/sosreport/sos/issues)

**Job fit.** High for Nutanix's Systems Reliability Engineer roles and other virtualization and networking support roles. Barrier: low-medium.

### Project 9 — Jepsen analysis of a distributed database

**6 months · laptop or five small cloud VMs.** Write a Jepsen test for an open-source distributed database that has no recent Jepsen analysis, run it under faults, and publish the results with the project's maintainers.

**Difficulty:** Advanced · **Skills to start:** Clojure, Linux, Docker, consistency models.

**Why it is worth solving.** Jepsen analyses are the industry's reference for whether a distributed database keeps its consistency promises ([Jepsen analyses](https://jepsen.io/analyses)). Jepsen's checker, Elle, finds isolation anomalies in recorded histories ([Elle, arXiv 2003.10554](https://arxiv.org/abs/2003.10554)). A credible new analysis is research-level work, and it requires the same reasoning about correctness that storage teams need.

**Hardware and tools**

- A laptop with containers; five small cloud VMs for realistic network faults
- Clojure, [Jepsen](https://github.com/jepsen-io/jepsen), [Elle](https://github.com/jepsen-io/elle)

**Timeline**

1. Month 1: learn Jepsen and reproduce a published analysis.
2. Month 2: choose the target database with its maintainers; write the client and the setup.
3. Month 3: define workloads and the consistency model the database promises.
4. Month 4: run fault campaigns (partitions, crashes, clock skew).
5. Month 5: confirm the findings and report them to the maintainers.
6. Month 6: publish the analysis and a workshop-paper draft.

**Team.** Setup and client · workloads and checkers · fault campaigns and write-up. About 15–20 hours a week per student.

**Deliverables.** A published Jepsen test and analysis; bugs confirmed with the maintainers.

**Codebase and possible PRs.** [Jepsen](https://github.com/jepsen-io/jepsen) · **Direct:** [published analyses, to find databases not yet covered](https://jepsen.io/analyses)

**Job fit.** Very high for distributed-systems and storage roles; it is the strongest project here. Barrier: high.

### Project 10 — Cross-cluster disaster recovery with Velero

**6 months · laptop.** Build and contribute cross-cluster disaster recovery for stateful Kubernetes applications on Velero, and measure data loss and recovery time under a standard workload.

**Difficulty:** Advanced · **Skills to start:** Go, Kubernetes, Velero, object storage (MinIO), databases.

**Why it is worth solving.** Nutanix defines disaster recovery by the recovery point objective (RPO), the amount of data lost, and the recovery time objective (RTO), the time to recover ([DR services](https://www.nutanixbible.com/13a-book-of-dr-services.html)). Running [YCSB](https://github.com/brianfrankcooper/YCSB), the standard cloud-serving benchmark, during failover gives an objective measure of both. [Velero](https://github.com/velero-io/velero) is the main open-source backup tool for Kubernetes.

**Hardware and tools**

- A laptop with two kind clusters
- Go, Velero, CSI hostpath driver, object storage (MinIO), YCSB

**Timeline**

1. Month 1: set up two clusters with Velero and object storage, and run a database under YCSB load.
2. Month 2: add policy-based scheduled replication to the second cluster.
3. Month 3: build failover orchestration, with ordering for multi-tier applications.
4. Month 4: add failback and re-protection.
5. Month 5: run failure drills and measure RPO and RTO under YCSB load.
6. Month 6: upstream contributions to Velero and a write-up.

**Team.** Replication · failover and failback · drills and measurement. About 15–20 hours a week per student.

**Deliverables.** Merged Velero contributions; measured RPO and RTO under load.

**Codebase and possible PRs.** [Velero](https://github.com/velero-io/velero) · **Related:** [#10728 incremental restore leaks a baseline snapshot](https://github.com/velero-io/velero/issues/10728) · **Related:** [#10693 backup deletion leaves retained snapshots](https://github.com/velero-io/velero/issues/10693) · **Related:** [#10118 snapshot label selector on CSI restore](https://github.com/velero-io/velero/issues/10118)

**Job fit.** High for Kubernetes data-services and disaster-recovery roles. Barrier: medium-high.

### Project 11 — Reboot-free hypervisor updates and faster live migration

**6 months · Linux host with KVM.** Contribute to the Linux kernel and QEMU work that lets a hypervisor host update its kernel without stopping its virtual machines, and that makes live migration faster and more predictable.

**Difficulty:** Advanced · **Skills to start:** C, Linux kernel builds, email patch workflow, x86 virtualization (KVM).

**Why it is worth solving.** Nutanix's hypervisor team describes exactly this work: "pushing the limits of VM live migrations towards speed and predictability, or rethinking why a hypervisor upgrade should need a reboot at all". Its Linux and kernel roles ask for x86 virtualization and the KVM stack, with "code contributions to the Linux kernel/virtualization stack" as a plus ([posting](https://in.linkedin.com/jobs/view/4402330730)). The upstream Linux solution is the kernel's [Live Update Orchestrator](https://docs.kernel.org/core-api/liveupdate.html), which uses kexec (booting a new kernel directly from the running one). The kernel documentation describes it as "a kexec-based reboot process that allows a running kernel to be updated … while preserving the state of selected resources", built on [Kexec HandOver](https://docs.kernel.org/core-api/kho/index.html). The migration design builds on [Clark et al., NSDI 2005](https://www.usenix.org/conference/nsdi-05/live-migration-virtual-machines). AI workloads raise the stakes: Nutanix live-migrates VMs with NVIDIA virtual GPUs only on specific driver versions, and not VMs with a whole GPU passed through ([vGPU on Nutanix](https://portal.nutanix.com/page/documents/solutions/details?targetId=TN-2046-vGPU-on-Nutanix%3ATN-2046-vGPU-on-Nutanix)). Linux added the interface that lets passed-through devices migrate in v5.18 ([VFIO pull](https://lkml.iu.edu/hypermail/linux/kernel/2203.2/07240.html), [QEMU VFIO migration](https://qemu.readthedocs.io/en/master/devel/migration/vfio.html)); measuring how device state affects downtime is a stretch goal for teams with suitable hardware.

**Hardware and tools**

- A Linux machine with KVM, plus a spare machine or cloud VM whose kernel can be replaced and rebooted
- C, the Linux kernel, [QEMU migration](https://www.qemu.org/docs/master/devel/migration/index.html), [kvm-unit-tests](https://gitlab.com/kvm-unit-tests/kvm-unit-tests), [kselftest](https://docs.kernel.org/dev-tools/kselftest.html), [syzkaller](https://github.com/google/syzkaller)

**Timeline**

1. Month 1: build and boot custom kernels; read the [patch submission guide](https://docs.kernel.org/process/submitting-patches.html); fix one bug reported by [syzbot](https://syzkaller.appspot.com/upstream), which had 1,329 open bugs at the time of writing.
2. Month 2: run the Live Update and Kexec HandOver code paths; measure update time and what state survives.
3. Month 3: measure QEMU live-migration downtime and total time under memory-heavy load.
4. Months 4–5: develop and submit one improvement to live update, to KVM, or to QEMU migration, with tests in kselftest or kvm-unit-tests.
5. Month 6: respond to review on the mailing lists and write up the results.

**Team.** Kernel build and testing · live update · migration measurement and patches. About 15–20 hours a week per student.

**Deliverables.** Kernel or QEMU patches submitted (merged if accepted); downtime measurements for updates and migrations.

**Codebase and possible PRs.** [Linux KVM mailing list](https://lore.kernel.org/kvm/) · **Direct:** [open syzbot KVM bugs](https://syzkaller.appspot.com/upstream/s/kvm) · **Related:** [QEMU #4771 migration heap overflow in eeprom93xx](https://gitlab.com/qemu-project/qemu/-/work_items/4771) · **Related:** [QEMU #4776 missing migration bounds checks in vmbus](https://gitlab.com/qemu-project/qemu/-/work_items/4776)

**Job fit.** Very high for Nutanix's hypervisor and Linux-kernel roles; kernel contributions are rare among students. Barrier: very high. One structured way to start is the Linux Foundation's [LFX Mentorship](https://mentorship.lfx.linuxfoundation.org/) program.

### Project 12 — GPU scheduling and sharing on Kubernetes for AI inference

**12 weeks · one gaming GPU (GeForce RTX, 8 GB or more) or a cloud GPU.** Run AI inference workloads on a Kubernetes cluster, compare NVIDIA's two ways of sharing a GPU (the device plugin and the newer dynamic resource allocation (DRA) driver), add fair queueing with Kueue, meter GPU use per tenant, and contribute fixes upstream.

**Difficulty:** Intermediate · **Skills to start:** Go, Kubernetes basics, Docker, Python, Prometheus basics.

**Why it is worth solving.** Nutanix is building GPU and Kubernetes services for AI clouds, runs Kubernetes directly on bare-metal GPU servers, and meters usage for showback ([press release](https://www.nutanix.com/press-releases/2026/nutanix-delivers-complete-platform-for-the-agentic-ai-era)). Kubernetes made DRA generally available in v1.34 as the new way to request GPUs ([Kubernetes blog](https://kubernetes.io/blog/2025/09/01/kubernetes-v1-34-dra-updates/)). NVIDIA hired new graduates in 2026 for "Accelerated Kubernetes Performance and Scale" ([posting](https://jobs.anitab.org/companies/nvidia/jobs/86821570-systems-software-engineer-accelerated-kubernetes-performance-and-scale-new-college-grad-2026)), and AI engineer is the fastest-rising role on LinkedIn's 2026 list in the US, Bengaluru, Pune and Hyderabad.

**Hardware and tools**

- One gaming GPU (GeForce RTX, 8 GB or more) on a Linux machine, or a cloud GPU instance
- A single-node Kubernetes cluster; NVIDIA's [device plugin](https://github.com/NVIDIA/k8s-device-plugin) and [DRA driver](https://github.com/NVIDIA/k8s-dra-driver-gpu), both of which support time-slicing a GPU between pods
- [Kueue](https://github.com/kubernetes-sigs/kueue) for queueing and fair sharing; [DCGM exporter](https://github.com/NVIDIA/dcgm-exporter) and Prometheus for GPU metrics
- [inference-perf](https://github.com/kubernetes-sigs/inference-perf), the Kubernetes project's benchmark for generative-AI inference, and a small open model served by vLLM

**Timeline**

1. Weeks 1–2: set up Kubernetes with the GPU, the device plugin and DCGM metrics; serve one small model.
2. Weeks 3–4: run inference-perf for one tenant to get baseline latency and throughput.
3. Weeks 5–6: share the GPU between tenants with device-plugin time-slicing, then with the DRA driver; measure p95 latency, throughput and GPU utilization for each.
4. Weeks 7–8: add Kueue queues and quotas for two tenants; measure queue wait and fairness under bursty load.
5. Week 9: build per-tenant GPU metering from DCGM metrics, and check it against measured use.
6. Weeks 10–11: fix one upstream issue (see below) and add a test.
7. Week 12: release the setup, benchmarks and write-up.

**Team.** One student owns the cluster and GPU drivers, one scheduling and metering, and one benchmarking and upstream fixes. About 12–15 hours a week per student.

**Deliverables.** A reproducible GPU Kubernetes setup; p95 latency, throughput and utilization for each sharing method; queue wait and fairness with Kueue; per-tenant GPU metering; an upstream pull request.

**Codebase and possible PRs.** [NVIDIA DRA driver](https://github.com/NVIDIA/k8s-dra-driver-gpu), [Kueue](https://github.com/kubernetes-sigs/kueue), [inference-perf](https://github.com/kubernetes-sigs/inference-perf) · **Direct:** [DRA driver #1629 time-slice reset fails on GPUs that report it as not supported](https://github.com/NVIDIA/k8s-dra-driver-gpu/issues/1629), which affects consumer GPUs · **Starter:** [Kueue #5172 document the two-step admission cycle](https://github.com/kubernetes-sigs/kueue/issues/5172)

**Job fit.** High for Kubernetes platform roles on GPU and AI workloads, at Nutanix (its Kubernetes platform) and at NVIDIA and AI clouds. Barrier: medium.

## Demand in India

- **Nutanix (Bengaluru and Pune):** LinkedIn showed 43 Nutanix postings in Bengaluru and Pune at the time of writing. The largest engineering groups were Systems Reliability Engineers for virtualization and networking (about 13) and Linux and kernel engineers for the hypervisor (4), followed by Kubernetes platform (NKP), SDET, and Go distributed-systems roles. It also hires storage engineers in C++ for the Core Data Path. Its Bengaluru center brings together engineering, R&D and support ([Channel Drive](https://channeldrive.in/applications/nutanix-inaugurates-new-india-hq-at-bengaluru-to-spur-innovation/)).
- **NVIDIA (Bengaluru):** its Compute Platform SRE role asks for GPU-enabled Kubernetes and KubeVirt clusters ([posting](https://jobs.anitab.org/companies/nvidia/jobs/93480241-senior-staff-site-reliability-engineer-compute-platform)).
- **For Kerala students:** these roles are in Bengaluru and Pune. Merged pull requests and benchmark results count the same from anywhere.

## How hiring managers will judge your project

| Project | What it shows | Judge it by |
| --- | --- | --- |
| 1. etcd robustness | Correctness under failure | Merged tests; bugs found |
| 2. Ceph Crimson | C++ storage data path | Merged PRs; CBT and fio gains |
| 3. Kubernetes scalability | Control-plane performance | SLO results by cluster size |
| 4. CSI and Velero | Kubernetes storage APIs | Passing CSI end-to-end suite; merged PRs |
| 5. Cluster API | Cluster lifecycle | Conformance after upgrades |
| 6. KubeVirt migration | Virtualization on Kubernetes | Migration downtime; merged PRs |
| 7. Ceph fault injection | Test design for distributed systems | Real bugs filed |
| 8. Fault diagnosis | Virtualization and networking troubleshooting | Diagnosis accuracy; upstream sos plugins |
| 9. Jepsen analysis | Consistency and correctness | Published analysis; confirmed bugs |
| 10. Disaster recovery | Data protection | RPO and RTO under YCSB load |
| 11. Hypervisor live update | Kernel and KVM engineering | Kernel or QEMU patches submitted for review; update and migration downtime |
| 12. GPU Kubernetes for AI | GPU and Kubernetes platform engineering | inference-perf results per sharing method; queue fairness; an upstream PR |

- **Bring:** merged pull requests with your names, benchmark numbers with the exact command to reproduce them, and a short demo of a failure and recovery.
- **Prepare to explain:** what happens to a write when a node fails during the request. Storage interviews often start there.

## Sources

Every link was opened and checked on 2026-10-31 or 2026-11-12. Nutanix's own careers site blocks automated reading, so its postings were verified through mirrored job boards.

- **Nutanix architecture:** [AOS](https://www.nutanixbible.com/4-book-of-aos.html) · [IO path](https://www.nutanixbible.com/4g-book-of-aos-data-io-path.html) · [data efficiency](https://www.nutanixbible.com/4h-book-of-aos-data-efficiency.html) · [resilience](https://www.nutanixbible.com/4i-book-of-aos-data-resilience-and-ha.html) · [AHV](https://www.nutanixbible.com/5a-book-of-ahv-architecture.html) · [DR services](https://www.nutanixbible.com/13a-book-of-dr-services.html)
- **Postings:** [Nutanix MTS 4 Core Data Path](https://careers.blumbergcapital.com/companies/nutanix/jobs/83881983-member-of-technical-staff-4-core-data-path) · [Nutanix MTS, Bengaluru](https://careers.blumbergcapital.com/companies/nutanix/jobs/78622808-member-of-technical-staff) · [Nutanix Jobvite listings](https://jobs.jobvite.com/nutanix/job/oONPAfwK) · [Anthropic Kubernetes platform](https://jobs.accel.com/companies/anthropic/jobs/82940657-senior-staff-software-engineer-kubernetes-platform) · [NVIDIA Compute Platform SRE, Bengaluru](https://jobs.anitab.org/companies/nvidia/jobs/93480241-senior-staff-site-reliability-engineer-compute-platform)
- **Benchmarks:** [etcd robustness tests](https://github.com/etcd-io/etcd/tree/main/tests/robustness) · [etcd performance](https://etcd.io/docs/v3.6/op-guide/performance/) · [Ceph Benchmarking Tool](https://github.com/ceph/cbt) · [fio](https://github.com/axboe/fio) · [Kubernetes scalability SLOs](https://github.com/kubernetes/community/blob/master/sig-scalability/slos/slos.md) · [ClusterLoader2](https://github.com/kubernetes/perf-tests/tree/master/clusterloader2) · [CSI end-to-end tests](https://github.com/kubernetes/kubernetes/tree/master/test/e2e/storage/external) · [CNCF conformance](https://github.com/cncf/k8s-conformance) · [Sonobuoy](https://github.com/vmware-tanzu/sonobuoy) · [KubeVirt performance tests](https://github.com/kubevirt/kubevirt/tree/main/tests/performance) · [Jepsen analyses](https://jepsen.io/analyses) · [YCSB](https://github.com/brianfrankcooper/YCSB)
- **Research:** [Ceph, OSDI 2006](https://www.usenix.org/conference/osdi-06/ceph-scalable-high-performance-distributed-file-system) · [Borg](https://research.google/pubs/large-scale-cluster-management-at-google-with-borg/) · [Live migration, NSDI 2005](https://www.usenix.org/conference/nsdi-05/live-migration-virtual-machines) · [Elle, arXiv 2003.10554](https://arxiv.org/abs/2003.10554) · [Jepsen etcd 3.4.3](https://jepsen.io/analyses/etcd-3.4.3)
- **Linux kernel and virtualization:** [Live Update Orchestrator](https://docs.kernel.org/core-api/liveupdate.html) · [Kexec HandOver](https://docs.kernel.org/core-api/kho/index.html) · [QEMU migration](https://www.qemu.org/docs/master/devel/migration/index.html) · [kvm-unit-tests](https://gitlab.com/kvm-unit-tests/kvm-unit-tests) · [kselftest](https://docs.kernel.org/dev-tools/kselftest.html) · [syzkaller](https://github.com/google/syzkaller) · [syzbot](https://syzkaller.appspot.com/upstream) · [submitting patches](https://docs.kernel.org/process/submitting-patches.html) · [LFX Mentorship](https://mentorship.lfx.linuxfoundation.org/) · [libvirt](https://gitlab.com/libvirt/libvirt) · [Open vSwitch](https://github.com/openvswitch/ovs) · [retis](https://github.com/retis-org/retis) · [bpftrace](https://github.com/bpftrace/bpftrace) · [iperf3](https://github.com/esnet/iperf) · [sos](https://github.com/sosreport/sos)
- **More Nutanix postings (LinkedIn):** [Staff Engineer, Linux kernel developer](https://in.linkedin.com/jobs/view/4402330730) · [Systems Reliability Engineer II, Pune](https://in.linkedin.com/jobs/view/4478444487)
- **Projects and tools:** [etcd](https://github.com/etcd-io/etcd) · [Porcupine](https://github.com/anishathalye/porcupine) · [Ceph](https://github.com/ceph/ceph) · [Crimson](https://docs.ceph.com/en/latest/dev/crimson/) · [Ceph dev cluster](https://docs.ceph.com/en/latest/dev/dev_cluster_deployment/) · [teuthology](https://github.com/ceph/teuthology) · [Seastar](https://github.com/scylladb/seastar) · [KWOK](https://github.com/kubernetes-sigs/kwok) · [kind](https://kind.sigs.k8s.io/) · [CSI volume snapshots](https://kubernetes.io/docs/concepts/storage/volume-snapshots/) · [external-snapshotter](https://github.com/kubernetes-csi/external-snapshotter) · [CSI hostpath driver](https://github.com/kubernetes-csi/csi-driver-host-path) · [Velero](https://github.com/velero-io/velero) · [Velero wiki](https://github.com/velero-io/velero/wiki) · [Cluster API](https://cluster-api.sigs.k8s.io/) · [Nutanix CAPX](https://github.com/nutanix-cloud-native/cluster-api-provider-nutanix) · [KubeVirt](https://github.com/kubevirt/kubevirt) · [KubeVirt live migration](https://kubevirt.io/user-guide/compute/live_migration/) · [Jepsen](https://github.com/jepsen-io/jepsen) · [Elle](https://github.com/jepsen-io/elle) · [pytest](https://docs.pytest.org/)
- **AI infrastructure (added 2026-11-12):** [Nutanix agentic AI platform](https://www.nutanix.com/press-releases/2026/nutanix-delivers-complete-platform-for-the-agentic-ai-era) · [vGPU on Nutanix](https://portal.nutanix.com/page/documents/solutions/details?targetId=TN-2046-vGPU-on-Nutanix%3ATN-2046-vGPU-on-Nutanix) · [Nutanix SDET posting, Pune](https://careers.nutanix.com/en/jobs/32377/member-of-technical-staff-3-sdetqa-python-plus-kubernetes-4-6-years/) · [NVIDIA new-grad Kubernetes performance posting](https://jobs.anitab.org/companies/nvidia/jobs/86821570-systems-software-engineer-accelerated-kubernetes-performance-and-scale-new-college-grad-2026) · [Kubernetes DRA GA](https://kubernetes.io/blog/2025/09/01/kubernetes-v1-34-dra-updates/) · [NVIDIA device plugin](https://github.com/NVIDIA/k8s-device-plugin) · [NVIDIA DRA driver](https://github.com/NVIDIA/k8s-dra-driver-gpu) · [Kueue](https://github.com/kubernetes-sigs/kueue) · [inference-perf](https://github.com/kubernetes-sigs/inference-perf) · [DCGM exporter](https://github.com/NVIDIA/dcgm-exporter) · [VectorDBBench](https://github.com/zilliztech/VectorDBBench) · [Milvus](https://github.com/milvus-io/milvus) · [VFIO migration in Linux 5.18](https://lkml.iu.edu/hypermail/linux/kernel/2203.2/07240.html) · [QEMU VFIO migration](https://qemu.readthedocs.io/en/master/devel/migration/vfio.html)
