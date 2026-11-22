# CSI snapshots and Velero: correct, consistent Kubernetes backups

**12 weeks · laptop.** Databases and other stateful applications on Kubernetes keep their data on persistent volumes, and backups of those volumes start from snapshots taken through the Container Storage Interface (CSI). A backup is only useful if every volume of an application is captured at the same moment and restores to a working state. Fix correctness bugs in the Kubernetes snapshot controller and in Velero, the main open-source Kubernetes backup tool, and prove each fix with the standard Kubernetes storage tests. Two tracks: an open-source track in external-snapshotter and Velero, and a self-contained track that needs no upstream merge.

**Difficulty: Intermediate**

**Skills to start:** Go, Kubernetes basics (pods, persistent volumes, custom resources), Linux, storage basics (block devices, file systems).

**Why it is worth solving.** Stateful workloads now run on Kubernetes in production. In the [Data on Kubernetes 2024 report](https://dok.community/data-on-kubernetes-2024-report/), nearly half of organizations run 50% or more of their data workloads on Kubernetes in production, and databases have been the most common use case for three years running. This now includes the vector databases behind retrieval-augmented generation, where "losing this data could set back critical AI workloads" ([CNCF](https://www.cncf.io/blog/2024/10/29/backup-and-recovery-for-vector-databases-on-kubernetes-using-kanister/)). Qdrant's Kubernetes operator, for example, takes backups as CSI volume snapshots ([Qdrant](https://qdrant.tech/documentation/hybrid-cloud/backup-restore/)). An application that spreads its data over several volumes needs all of them snapshotted at the same moment. Kubernetes added this as volume group snapshots, which became stable in v1.36 ([KEP-3476](https://github.com/kubernetes/enhancements/tree/master/keps/sig-storage/3476-volume-group-snapshot)) and are turned on by default from snapshot controller v8.7.0 ([changelog](https://github.com/kubernetes-csi/external-snapshotter/blob/v8.7.0/CHANGELOG/CHANGELOG-8.7.md)). [Velero](https://velero.io/docs/main/volume-group-snapshots/) uses them for crash-consistent multi-volume backups. Newly stable code that backup tools depend on is where data-loss bugs show up first.

**What students learn (technical)**

- Kubernetes snapshot objects and their life cycle: VolumeSnapshot, VolumeSnapshotContent, snapshot classes, binding, deletion policies and finalizers ([volume snapshots](https://kubernetes.io/docs/concepts/storage/volume-snapshots/))
- Group snapshots: how one request becomes a consistent set of member snapshots, and what "crash-consistent" does and does not promise
- The controller pattern: reconcile loops, idempotency, and recovering after a controller restart halfway through an operation
- The CSI interface between Kubernetes and storage drivers ([CSI spec](https://github.com/container-storage-interface/spec)), using the [CSI hostpath driver](https://github.com/kubernetes-csi/csi-driver-host-path) as a reference
- How a backup tool moves snapshot data to object storage and restores it ([Velero CSI snapshot data movement](https://velero.io/docs/main/csi-snapshot-data-movement/))
- Recovery point and recovery time objectives (RPO, RTO), and how to check that a restore is actually correct

**Track A: open source (external-snapshotter and Velero)**

- *Work area, not a fixed issue list.* The area is growing:
  - Velero issues and pull requests (excluding bots) went from 347 (May–Jul 2026) to 606 (Aug–Oct), and those mentioning snapshots from 78 to 181.
  - external-snapshotter went from 22 to 42.
  - Pick issues in week 1. On 2026-11-21, 19 of 22 open external-snapshotter issues and 71 open Velero issues mentioning snapshots had no assignee.
- *Example open, unassigned issues (2026-11-21):* [external-snapshotter #1522 deleting a group snapshot fails permanently when no member snapshots were recorded](https://github.com/kubernetes-csi/external-snapshotter/issues/1522) · [external-snapshotter #1525 binding a pre-provisioned snapshot overwrites its snapshot class](https://github.com/kubernetes-csi/external-snapshotter/issues/1525) · [external-snapshotter #1526 group snapshot volume selection ignores label match expressions](https://github.com/kubernetes-csi/external-snapshotter/issues/1526) · [Velero #10860 a backup fails partially when a volume is deleted while it runs](https://github.com/velero-io/velero/issues/10860) · [Velero #10731 deleting a backup silently deletes restores in progress from it](https://github.com/velero-io/velero/issues/10731)
- *Work:* reproduce two or three bugs on kind, fix them with unit and end-to-end tests, and add a test that restarts the controller mid-operation.
- *Deliverables:* merged fixes and tests; passing CSI end-to-end snapshot and group-snapshot suites.

**Track B: self-contained**

- Build a restore-correctness checker in Go. Run a workload that writes ordered records across two or more volumes, take group snapshots on the CSI hostpath driver at random moments, restore them, and check that each restored set is a consistent point in time (no volume ahead of another).
- Inject failures during snapshot and restore (controller restarts, deleted volumes, an unavailable object store) and report which ones lose data or leave objects behind.
- *Deliverables:* the checker with tests; a report on consistency and leaked snapshots under failures; restore time for each case.

**Timeline**

1. Weeks 1–2: run kind with the CSI hostpath driver, the snapshot controller and Velero with an S3-compatible object store; take, restore and delete single and group snapshots; run the CSI end-to-end snapshot tests.
2. Weeks 3–5: reproduce chosen issues (Track A) or build the workload and checker (Track B).
3. Weeks 6–10: fix the issues with tests (Track A) or add failure injection and run the experiments (Track B).
4. Week 11: pass the CSI end-to-end suites and Velero's end-to-end tests on the changes; measure restore time.
5. Week 12: respond to review; write up.

**Industry benchmark.** The Kubernetes CSI end-to-end storage suites for [snapshots](https://github.com/kubernetes/kubernetes/blob/master/test/e2e/storage/testsuites/snapshottable.go) and [group snapshots](https://github.com/kubernetes/kubernetes/blob/master/test/e2e/storage/testsuites/volume_group_snapshottable.go), including their stress variants, run through the [external-driver harness](https://github.com/kubernetes/kubernetes/tree/master/test/e2e/storage/external); [csi-sanity](https://github.com/kubernetes-csi/csi-test) for driver snapshot calls; [Velero's end-to-end tests](https://github.com/velero-io/velero/tree/main/test/e2e); RPO and RTO as defined in [NIST SP 800-34](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final).

**Team.** One student owns the snapshot controller or checker, one Velero or failure injection, and one end-to-end testing and measurement. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Everpure](https://job-boards.greenhouse.io/purestorage/jobs/8113513), [Rubrik](https://www.rubrik.com/company/careers/departments/job.8122613?gh_jid=8122613)
- *India:* [Everpure](https://job-boards.greenhouse.io/purestorage/jobs/8023892), [Rubrik](https://www.rubrik.com/company/careers/departments/job.8327940?gh_jid=8327940), [Druva](https://www.druva.com/why-druva/explore/careers/jobs/8598308002/?gh_jid=8598308002)
- *Indian startups in this area:* [MeshDefend](https://indianstartupnews.com/funding/bengaluru-based-meshdefend-raises-23-million-from-kalaari-capital-others-10626680)
- *Job listings, November 2026:* Kubernetes: US 10,104, India 22,948; distributed systems: US 5,617, India up to 29,100 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: distributed systems 4.2% → 5.5% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for Kubernetes storage, data-protection and platform roles. Barrier: medium.
