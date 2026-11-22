# Distributed systems and infrastructure projects: student guide

As of 2026-11-21

Eleven project specifications for teams of three students. Each project works in a growing open-source area of cloud infrastructure: Kubernetes, Ceph, Linux and KVM, Open vSwitch and OVN, or distributed databases. Each has two tracks: an open-source track that lands fixes upstream, and a self-contained track that needs no upstream merge. Each is measured against an industry benchmark. Eight projects run for 12 weeks and three for 6 months. Only project 11 needs a GPU, and a gaming GPU is enough.

## The problem worth solving

Cloud and AI infrastructure runs on distributed systems that must not lose data, must stay up while machines are replaced, and must share expensive hardware fairly. The engineers who build and debug these systems are hired by cloud providers, GPU clouds, AI labs, storage and data-protection companies, and database companies, in the US and in India.

- **Kubernetes is the common layer.** Clusters schedule AI jobs across thousands of accelerators, replace nodes on every release, and now run databases and virtual machines (projects 1, 3, 4, 5, 7, 9, 11).
- **Storage and data protection must survive failure.** Erasure coding, snapshots, replication and failover are where data-loss bugs appear (projects 2, 4, 9).
- **Virtualization keeps moving.** Hosts are patched and repaired while VMs keep running, through live migration and reboot-free kernel updates (projects 6, 10), and VM networks are software that has to be debugged layer by layer (project 7).
- **Correctness has to be proven.** Jepsen analyses and deterministic simulation are how the industry finds consistency bugs before customers do (project 8).
- **Why open source.** Merged pull requests are public proof of skill, reviewed by the projects' own maintainers, and count the same from anywhere.

## Projects

1. [Kubernetes API server storage: watch cache and consistent reads](01-apiserver-storage.md) · 12 weeks · Intermediate · laptop · Kubernetes scalability SLOs
2. [Ceph data path: erasure coding, recovery and scrub](02-ceph-data-path.md) · 12 weeks · Advanced · Linux machine with an SSD · fio, Ceph's teuthology suites
3. [Scheduling large AI jobs on Kubernetes](03-ai-job-scheduling.md) · 12 weeks · Intermediate · laptop · Kueue performance tests, Alibaba GPU trace
4. [CSI snapshots and Velero](04-csi-snapshots-velero.md) · 12 weeks · Intermediate · laptop · Kubernetes CSI end-to-end suites, RPO and RTO
5. [Kubernetes node lifecycle with Karpenter](05-karpenter-node-lifecycle.md) · 12 weeks · Intermediate · laptop · pod startup latency SLO, disruption budgets
6. [Live migration of virtual machines in Cloud Hypervisor](06-cloud-hypervisor-live-migration.md) · 12 weeks · Advanced · Linux host with KVM · downtime, total time and data sent
7. [Virtual network fault diagnosis: OVN and Open vSwitch](07-ovn-virtual-network-diagnosis.md) · 12 weeks · Intermediate · Linux host with KVM · NetworkPolicy e2e suite, network SLIs
8. [Finding consistency bugs: Jepsen and deterministic simulation](08-dst-and-jepsen.md) · 6 months · Advanced · laptop or five small cloud VMs · Jepsen analyses, Elle, Porcupine
9. [Cross-cluster disaster recovery for stateful Kubernetes applications](09-kubernetes-cross-cluster-dr.md) · 6 months · Advanced · Linux workstation · RPO and RTO under database load
10. [Reboot-free kernel updates for virtualization hosts](10-live-kernel-update.md) · 6 months · Advanced · Linux host with KVM plus a spare machine · VM blackout time, kselftest, kvm-unit-tests
11. [GPU sharing on Kubernetes for AI inference](11-gpu-kubernetes-inference.md) · 12 weeks · Intermediate · one GPU · inference-perf latency and throughput

Each project file lists what students learn, both tracks, a timeline, the benchmark, companies hiring in the US and India, and job-listing counts.

## Hardware

- **Laptop (1, 3, 4, 5, 8):** Kubernetes runs locally in [kind](https://kind.sigs.k8s.io/), and [KWOK](https://github.com/kubernetes-sigs/kwok) simulates thousands of nodes on one machine.
- **Linux machine (2, 9):** Ceph's `vstart.sh` runs a development cluster on one machine ([Ceph dev cluster](https://docs.ceph.com/en/latest/dev/dev_cluster_deployment/)); project 9 runs two kind clusters.
- **Linux host with KVM (6, 7, 10):** real VMs need hardware virtualization. Project 10 also needs a spare machine or cloud VM whose kernel can be replaced.
- **GPU (11):** one GeForce RTX with 8 GB or more, or a cloud GPU.

## Getting started

1. **Pick issues in week 1.** Example issues in each project were open and unassigned on 2026-11-21. They are examples; choose current ones with the maintainers.
2. **Land one small fix early.** Each teammate aims to land one small fix in the first three weeks.
3. **Talk to maintainers first.** Comment on the issue or join the project's community meeting before writing code, so a maintainer expects the pull request.

## How hiring managers will judge the work

- **Bring:** merged pull requests with your names, benchmark numbers with the exact command to reproduce them, and a short demo of a failure and recovery.
- **Prepare to explain:** what happens to a write when a node fails during the request, and how you know your fix is correct.
