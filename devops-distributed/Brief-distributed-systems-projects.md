# Open-source distributed systems and infrastructure projects

As of 2026-10-31

Each issue link is labeled **Direct** (part of the project work), **Related** (the same code or tool the project uses) or **Starter** (a first contribution to that codebase).

### 1. etcd robustness testing

- This project extends etcd's robustness test suite with new failure scenarios and fixes the bugs that those scenarios find.
- etcd stores the state of every Kubernetes cluster, so its correctness matters to every cluster.
- **Difficulty:** Intermediate; **skills to start:** Go, Linux, Git, consensus and linearizability basics
- **Hardware:**
  - A laptop
- **Result:**
  - Merged robustness tests, bugs fixed or reported, and before-and-after benchmark results
- **Industry benchmark:**
  - etcd's [robustness suite](https://github.com/etcd-io/etcd/tree/main/tests/robustness), which checks results against a linearizability model, and etcd's [benchmark tool](https://etcd.io/docs/v3.6/op-guide/performance/)
- **Codebase and possible PRs:**
  - [etcd](https://github.com/etcd-io/etcd)
  - **Direct:** [#20622 add Watch variants to the traffic generator](https://github.com/etcd-io/etcd/issues/20622)
  - **Direct:** [#20623 add Keys and Count to the traffic generator](https://github.com/etcd-io/etcd/issues/20623)
  - **Direct:** [#20349 improve Watch revision-window coverage](https://github.com/etcd-io/etcd/issues/20349)

### 2. Ceph Crimson OSD contributions

- This project contributes C++ changes to [Crimson](https://docs.ceph.com/en/latest/dev/crimson/), the next-generation storage server (object storage daemon, OSD) of Ceph, built on the Seastar framework.
- Ceph's data path solves the same problems as a commercial distributed storage system: placement, replication, recovery and performance.
- **Difficulty:** Advanced; **skills to start:** Modern C++, Linux, async programming (Seastar), storage basics, CMake
- **Hardware:**
  - A Linux machine with an SSD
- **Result:**
  - Merged Ceph pull requests with measured performance before and after each change
- **Industry benchmark:**
  - The [Ceph Benchmarking Tool](https://github.com/ceph/cbt) and [fio](https://github.com/axboe/fio)
- **Codebase and possible PRs:**
  - [Ceph](https://github.com/ceph/ceph)
  - **Direct:** [Crimson issue tracker](https://tracker.ceph.com/projects/crimson/issues)
  - **Direct:** [open Crimson pull requests](https://github.com/ceph/ceph/pulls?q=is%3Aopen+is%3Apr+label%3Acrimson)

### 3. Kubernetes scalability testing

- This project simulates clusters of thousands of nodes on one laptop with [KWOK](https://github.com/kubernetes-sigs/kwok), runs Kubernetes' official scalability tests, and contributes new tests or fixes.
- It identifies the first scalability target that fails as a cluster grows, and explains why.
- **Difficulty:** Intermediate; **skills to start:** Go, Kubernetes basics, kind, Prometheus, Linux
- **Hardware:**
  - A laptop
- **Result:**
  - Merged test contributions and API-latency results by cluster size
- **Industry benchmark:**
  - Kubernetes [scalability service-level objectives (SLOs)](https://github.com/kubernetes/community/blob/master/sig-scalability/slos/slos.md), measured with [ClusterLoader2](https://github.com/kubernetes/perf-tests/tree/master/clusterloader2)
- **Codebase and possible PRs:**
  - [perf-tests](https://github.com/kubernetes/perf-tests)
  - **Related:** [#4520 StatefulSet check fails with volume claims](https://github.com/kubernetes/perf-tests/issues/4520)
  - **Related:** [#4515 HA and restart metric distortions](https://github.com/kubernetes/perf-tests/issues/4515)
  - **Related:** [#4431 reduce 5,000-node test runtime](https://github.com/kubernetes/perf-tests/issues/4431)

### 4. CSI snapshots and Velero data protection

- This project contributes to Kubernetes volume-snapshot tooling for the Container Storage Interface (CSI) and to [Velero](https://github.com/velero-io/velero), the main open-source backup tool for Kubernetes.
- Each change is tested against failures such as a controller restart during a backup.
- **Difficulty:** Intermediate; **skills to start:** Go, Kubernetes controllers and CRDs, kind, storage concepts
- **Hardware:**
  - A laptop
- **Result:**
  - Merged pull requests and verified restores
- **Industry benchmark:**
  - The Kubernetes [CSI end-to-end test suite](https://github.com/kubernetes/kubernetes/tree/master/test/e2e/storage/external)
- **Codebase and possible PRs:**
  - [external-snapshotter](https://github.com/kubernetes-csi/external-snapshotter), [Velero](https://github.com/velero-io/velero)
  - **Related:** [#1522 group snapshot deletion fails permanently](https://github.com/kubernetes-csi/external-snapshotter/issues/1522)
  - **Related:** [#1519 stale group snapshot readiness](https://github.com/kubernetes-csi/external-snapshotter/issues/1519)
  - **Related:** [Velero #10688 group snapshot members leaked](https://github.com/velero-io/velero/issues/10688)

### 5. Cluster lifecycle with Cluster API

- This project contributes to [Cluster API](https://cluster-api.sigs.k8s.io/), which creates, upgrades and scales Kubernetes clusters from configuration files.
- It shows that clusters keep passing the Kubernetes conformance tests, and that workloads stay available, through upgrades and scale-out.
- **Difficulty:** Intermediate; **skills to start:** Go, Kubernetes controllers and CRDs, Docker, kind
- **Hardware:**
  - A laptop
- **Result:**
  - Merged Cluster API pull requests, conformance results, and measured workload availability during upgrades
- **Industry benchmark:**
  - [CNCF Kubernetes conformance](https://github.com/cncf/k8s-conformance), run with [Sonobuoy](https://github.com/vmware-tanzu/sonobuoy)
- **Codebase and possible PRs:**
  - [Cluster API](https://github.com/kubernetes-sigs/cluster-api)
  - **Starter:** [#14321 MachinePool deletion timeouts](https://github.com/kubernetes-sigs/cluster-api/issues/14321)
  - **Related:** [#13822 stale health-check condition after recovery](https://github.com/kubernetes-sigs/cluster-api/issues/13822)
  - **Starter:** [#13591 graceful Machine disruption](https://github.com/kubernetes-sigs/cluster-api/issues/13591)

### 6. KubeVirt live migration

- This project improves live migration of virtual machines (moving a running VM to another host) in [KubeVirt](https://github.com/kubevirt/kubevirt), which runs VMs on Kubernetes.
- It measures migration downtime under memory-heavy and disk-heavy load.
- **Difficulty:** Advanced; **skills to start:** Go, Kubernetes, Linux, KVM and libvirt basics
- **Hardware:**
  - A Linux host with KVM
- **Result:**
  - Merged KubeVirt pull requests and downtime results before and after each change
- **Industry benchmark:**
  - KubeVirt's [performance tests](https://github.com/kubevirt/kubevirt/tree/main/tests/performance)
- **Codebase and possible PRs:**
  - [KubeVirt](https://github.com/kubevirt/kubevirt)
  - **Direct:** [#19694 containerDisk migration fails after 15 minutes](https://github.com/kubevirt/kubevirt/issues/19694)
  - **Direct:** [#17841 migration loses guest IPv6 address](https://github.com/kubevirt/kubevirt/issues/17841)
  - **Starter:** [#18020 flaky migration test](https://github.com/kubevirt/kubevirt/issues/18020)

### 7. Fault-injection testing for Ceph

- This project builds a Python test suite that writes data to a Ceph cluster, including a vector database ([Milvus](https://github.com/milvus-io/milvus)) for AI data, while injecting failures, and checks that no data is lost.
- It reports the bugs it finds upstream.
- **Difficulty:** Beginner to intermediate; **skills to start:** Python, pytest, Linux, basic networking (tc)
- **Hardware:**
  - A Linux machine
- **Result:**
  - An open-source test suite, bug reports filed upstream, and a campaign report with [VectorDBBench](https://github.com/zilliztech/VectorDBBench) recall and latency under each fault
- **Industry benchmark:**
  - [fio](https://github.com/axboe/fio) data verification under failure, following the method of Ceph's [teuthology](https://github.com/ceph/teuthology) and [Jepsen](https://github.com/jepsen-io/jepsen)
- **Codebase and possible PRs:**
  - [Ceph](https://github.com/ceph/ceph), [teuthology](https://github.com/ceph/teuthology)
  - **Related:** [Crimson issue tracker](https://tracker.ceph.com/projects/crimson/issues)
  - **Starter:** [teuthology #2252 SSH reconnect failures](https://github.com/ceph/teuthology/issues/2252)

### 8. Virtualization and networking fault diagnosis

- This project builds a lab of KVM virtual machines connected through Open vSwitch, injects realistic virtualization and network faults, and diagnoses each one with standard tools.
- It contributes evidence-collection improvements upstream to [sos](https://github.com/sosreport/sos), the standard support-data collection tool.
- **Difficulty:** Beginner to intermediate; **skills to start:** Linux administration, L2/L3 networking and VLANs, Python, KVM basics
- **Hardware:**
  - A Linux host with KVM
- **Result:**
  - A reproducible fault lab, runbooks, merged sos contributions, and diagnosis accuracy in a blind test
- **Industry benchmark:**
  - [iperf3](https://github.com/esnet/iperf) throughput, loss and latency before and after each fault and fix
- **Codebase and possible PRs:**
  - [sos](https://github.com/sosreport/sos)
  - **Related:** [#2696 fix the OVN database schema path](https://github.com/sosreport/sos/issues/2696)
  - **Related:** [open sos issues](https://github.com/sosreport/sos/issues)

### 9. Jepsen analysis of a distributed database

- This project writes a Jepsen test for an open-source distributed database that has no recent Jepsen analysis, runs it under faults, and publishes the results with the maintainers.
- It is research-level work that tests whether a database keeps its consistency promises.
- **Difficulty:** Advanced; **skills to start:** Clojure, Linux, Docker, consistency models
- **Hardware:**
  - A laptop, or five small cloud VMs for realistic network faults
- **Result:**
  - A published analysis and bugs confirmed with the maintainers
- **Industry benchmark:**
  - [Jepsen](https://jepsen.io/analyses) with the [Elle](https://github.com/jepsen-io/elle) checker
- **Codebase and possible PRs:**
  - [Jepsen](https://github.com/jepsen-io/jepsen)
  - **Direct:** [published analyses, to find databases not yet covered](https://jepsen.io/analyses)

### 10. Cross-cluster disaster recovery with Velero

- This project builds cross-cluster disaster recovery for stateful Kubernetes applications on Velero, with automated failover and failback.
- It measures data loss and recovery time under a standard workload.
- **Difficulty:** Advanced; **skills to start:** Go, Kubernetes, Velero, object storage (MinIO), databases
- **Hardware:**
  - A laptop
- **Result:**
  - Merged Velero contributions and measured recovery point and recovery time objectives (RPO and RTO)
- **Industry benchmark:**
  - RPO and RTO measured while [YCSB](https://github.com/brianfrankcooper/YCSB), the standard cloud-serving benchmark, runs against the application
- **Codebase and possible PRs:**
  - [Velero](https://github.com/velero-io/velero)
  - **Related:** [#10728 incremental restore leaks a baseline snapshot](https://github.com/velero-io/velero/issues/10728)
  - **Related:** [#10693 backup deletion leaves retained snapshots](https://github.com/velero-io/velero/issues/10693)
  - **Related:** [#10118 snapshot label selector on CSI restore](https://github.com/velero-io/velero/issues/10118)

### 11. Reboot-free hypervisor updates and faster live migration

- This project contributes to Linux kernel and QEMU work that lets a hypervisor host update its kernel without stopping its virtual machines, using the kernel's [Live Update Orchestrator](https://docs.kernel.org/core-api/liveupdate.html). It also makes live migration faster and more predictable, which matters more as VMs carry GPUs: Nutanix migrates vGPU VMs only on specific driver versions ([vGPU on Nutanix](https://portal.nutanix.com/page/documents/solutions/details?targetId=TN-2046-vGPU-on-Nutanix%3ATN-2046-vGPU-on-Nutanix)).
- It starts by fixing a bug reported by [syzbot](https://syzkaller.appspot.com/upstream), the kernel's automated fuzzing service.
- **Difficulty:** Advanced; **skills to start:** C, Linux kernel builds, email patch workflow, x86 virtualization (KVM)
- **Hardware:**
  - A Linux host with KVM, and a spare machine or cloud VM whose kernel can be replaced and rebooted
- **Result:**
  - Kernel or QEMU patches submitted for review, and measured downtime for updates and migrations
- **Industry benchmark:**
  - [kvm-unit-tests](https://gitlab.com/kvm-unit-tests/kvm-unit-tests), [kselftest](https://docs.kernel.org/dev-tools/kselftest.html), and QEMU [migration](https://www.qemu.org/docs/master/devel/migration/index.html) downtime
- **Codebase and possible PRs:**
  - [Linux KVM mailing list](https://lore.kernel.org/kvm/)
  - **Direct:** [open syzbot KVM bugs](https://syzkaller.appspot.com/upstream/s/kvm)
  - **Related:** [QEMU #4771 migration heap overflow in eeprom93xx](https://gitlab.com/qemu-project/qemu/-/work_items/4771)
  - **Related:** [QEMU #4776 missing migration bounds checks in vmbus](https://gitlab.com/qemu-project/qemu/-/work_items/4776)

### 12. GPU scheduling and sharing on Kubernetes for AI inference

- This project runs AI inference on Kubernetes with one GPU, compares NVIDIA's device plugin with its newer dynamic resource allocation (DRA) driver for sharing the GPU, adds fair queueing with [Kueue](https://github.com/kubernetes-sigs/kueue), and meters GPU use per tenant.
- It matches Nutanix's GPU and Kubernetes services for AI clouds ([press release](https://www.nutanix.com/press-releases/2026/nutanix-delivers-complete-platform-for-the-agentic-ai-era)) and NVIDIA's 2026 new-grad Kubernetes performance role.
- **Difficulty:** Intermediate; **skills to start:** Go, Kubernetes basics, Docker, Python, Prometheus basics
- **Hardware:**
  - One gaming GPU (GeForce RTX, 8 GB or more) or a cloud GPU
- **Result:**
  - p95 latency, throughput and GPU utilization per sharing method; queue wait and fairness; per-tenant metering
- **Industry benchmark:**
  - [inference-perf](https://github.com/kubernetes-sigs/inference-perf), the Kubernetes project's generative-AI inference benchmark, with [DCGM exporter](https://github.com/NVIDIA/dcgm-exporter) metrics
- **Codebase and possible PRs:**
  - [NVIDIA DRA driver](https://github.com/NVIDIA/k8s-dra-driver-gpu), [Kueue](https://github.com/kubernetes-sigs/kueue), [inference-perf](https://github.com/kubernetes-sigs/inference-perf)
  - **Direct:** [DRA driver #1629 time-slice reset fails on GPUs that report it as not supported](https://github.com/NVIDIA/k8s-dra-driver-gpu/issues/1629)
  - **Starter:** [Kueue #5172 document the two-step admission cycle](https://github.com/kubernetes-sigs/kueue/issues/5172)
