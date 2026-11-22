# Live migration of virtual machines in Cloud Hypervisor

**12 weeks · Linux host with KVM.** Live migration moves a running virtual machine from one physical host to another while it keeps running: its memory is copied over the network while the guest is still changing it, and the guest is paused only for a short final copy. Cloud providers depend on it to patch and repair hosts without disturbing customers. Fix correctness and performance problems in live migration in Cloud Hypervisor, an open-source virtual machine monitor written in Rust, and measure downtime under load. Two tracks: an open-source track in Cloud Hypervisor and a self-contained track that needs no upstream merge.

**Difficulty: Advanced**

**Skills to start:** Rust, Linux, operating-systems basics (virtual memory, page tables, processes), basic networking.

**Why it is worth solving.** Public clouds move customer VMs between hosts all the time so they can maintain hardware and software. Google Compute Engine says live migration "lets Google Cloud perform maintenance without interrupting a workload, rebooting an instance", with a disruption "typically much less than 1 second" ([Google Cloud](https://docs.cloud.google.com/compute/docs/instances/live-migration-process)). Azure says more than 90 percent of its IaaS VMs are eligible for live migration, with a pause "typically lasting no more than 5 seconds" ([Azure](https://learn.microsoft.com/en-us/azure/virtual-machines/maintenance-and-updates)). GPU machines are the main exception. Google Compute Engine stops VMs with GPUs for maintenance instead of migrating them, and Cloud TPUs don't support live migration at all ([Google Cloud](https://docs.cloud.google.com/compute/docs/instances/live-migration-process)). NVIDIA does support live migration of vGPU VMs on KVM, with "seconds of stun time" ([NVIDIA](https://docs.nvidia.com/ai-enterprise/release-9/latest/infra-software/vgpu/features/live-migration.html)). The standard design is pre-copy migration ([Clark et al., NSDI 2005](https://www.usenix.org/conference/nsdi-05/live-migration-virtual-machines)), with post-copy, which resumes the VM first and fetches memory on demand, as the alternative ([QEMU post-copy](https://www.qemu.org/docs/master/devel/migration/postcopy.html)). [Cloud Hypervisor](https://www.cloudhypervisor.org/) is a Linux Foundation project backed by Alibaba, AMD, ARM, ByteDance, Intel, Microsoft, SAP and Tencent Cloud, and supported by [Kata Containers](https://github.com/kata-containers/kata-containers). Its migration code is being actively built out: post-copy, TLS transport, cancellation and failure handling ([live migration docs](https://github.com/cloud-hypervisor/cloud-hypervisor/blob/main/docs/live_migration.md)).

**What students learn (technical)**

- How a virtual machine monitor uses KVM: guest memory, vCPUs and device state ([KVM API](https://docs.kernel.org/virt/kvm/api.html))
- Pre-copy migration: dirty-page tracking, iterative copy rounds, convergence, and the downtime budget
- Post-copy migration and on-demand memory restore with [userfaultfd](https://docs.kernel.org/admin-guide/mm/userfaultfd.html), and why a lost connection during post-copy is dangerous
- Failure semantics: what the source and destination must each do when a migration fails partway, so the VM never runs twice or not at all
- Migrating device state: virtio, vhost-user and passed-through devices ([VFIO migration](https://www.qemu.org/docs/master/devel/migration/vfio.html))
- Dirty-log scaling for very large VMs, including the KVM dirty ring ([LWN](https://lwn.net/Articles/833206/))
- Measuring downtime, total migration time and data transferred under memory-heavy load

**Track A: open source (Cloud Hypervisor)**

- *Work area, not a fixed issue list.* Cloud Hypervisor's migration work is growing: issues and pull requests mentioning migration went from 99 (May–Jul 2026) to 122 (Aug–Oct). Pick issues in week 1; 31 open issues mentioning migration had no assignee on 2026-11-21. The maintainers track the work in [#7111](https://github.com/cloud-hypervisor/cloud-hypervisor/issues/7111).
- *Example open, unassigned issues (2026-11-21):* [#8891 post-copy sender reports success when the destination dies](https://github.com/cloud-hypervisor/cloud-hypervisor/issues/8891) · [#9217 vDPA and vhost-user devices are not reconnected after a failed migration](https://github.com/cloud-hypervisor/cloud-hypervisor/issues/9217) · [#8744 report on-demand restore prefault numbers so the mode can be measured](https://github.com/cloud-hypervisor/cloud-hypervisor/issues/8744) · [#7816 cut per-round dirty-page fetch cost for large VMs](https://github.com/cloud-hypervisor/cloud-hypervisor/issues/7816) · [#8567 live migration of passed-through devices behind a virtual IOMMU](https://github.com/cloud-hypervisor/cloud-hypervisor/issues/8567)
- *Work:* fix two or three of these with integration tests, starting from a measurement issue such as #8744, and measure migration downtime before and after.
- *Deliverables:* merged fixes and tests; before-and-after downtime and migration-time measurements.

**Track B: self-contained**

- Build a small virtual machine monitor in Rust with [kvm-ioctls](https://docs.rs/kvm-ioctls/latest/kvm_ioctls/) that boots a tiny guest which keeps writing to its memory, then migrate it live between two processes over TCP: pre-copy using KVM's dirty log, then post-copy using userfaultfd.
- Inject failures (killing the connection at each protocol step) and show the VM ends up running in exactly one place.
- *Deliverables:* the monitor and migration code with tests; a report on downtime, total time and bytes sent against dirty rate for pre-copy and post-copy, plus the failure-case results.

**Timeline**

1. Weeks 1–2: [build Cloud Hypervisor](https://github.com/cloud-hypervisor/cloud-hypervisor/blob/main/docs/building.md), boot a guest, and migrate it on one host; read the migration protocol.
2. Weeks 3–4: set up a downtime measurement under memory load (Track A) or boot a guest in your own monitor (Track B).
3. Weeks 5–9: fix the chosen issues with tests (Track A) or add pre-copy, post-copy and failure handling (Track B).
4. Weeks 10–11: measure at several memory sizes and dirty rates.
5. Week 12: write up.

**Industry benchmark.** The metrics from Clark et al.: downtime, total migration time and data transferred, measured at fixed dirty rates from [stress-ng](https://github.com/ColinIanKing/stress-ng) memory stressors and under a key-value workload driven by [memtier_benchmark](https://github.com/RedisLabs/memtier_benchmark). Compare against cloud reference points (Google: typically much less than 1 second; Azure: typically no more than 5 seconds). For Track A, also report Cloud Hypervisor's own [performance-metrics](https://github.com/cloud-hypervisor/cloud-hypervisor/tree/main/performance-metrics) before and after.

**Team.** One student owns the test setup and failure tests, one the fixes or the migration code, and one measurement. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Crusoe](https://jobs.ashbyhq.com/Crusoe/96e432f0-e731-4bff-8710-ede762fc2993), [CoreWeave](https://job-boards.greenhouse.io/coreweave/jobs/4730626006)
- *India:* [Nutanix](https://in.linkedin.com/jobs/view/senior-member-of-technical-staff-linux-kernel-at-nutanix-4449103812), [Hewlett Packard Enterprise](https://in.linkedin.com/jobs/view/senior-developer-%E2%80%93-virtualization-at-hewlett-packard-enterprise-4492222752)
- *Indian startups in this area:* [Neysa](https://entrackr.com/news/gen-ai-startup-neysa-turns-unicorn-after-blackstone-led-12-bn-funding-11109995), [Yotta](https://inc42.com/features/how-yotta-is-building-its-ai-infra-playbook-to-serve-global-enterprises/)
- *Job listings, November 2026:* Rust: US 1,827, India 121; distributed systems: US 5,617, India up to 29,100 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: Rust 7.5% → 8.5% and Linux kernel 1.1% → 1.4% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for hypervisor, virtualization and cloud-infrastructure roles. Barrier: high (KVM internals and Rust).
