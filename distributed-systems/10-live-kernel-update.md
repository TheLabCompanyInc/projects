# Reboot-free kernel updates for virtualization hosts

**6 months · Linux machine with KVM, plus a spare machine or cloud VM whose kernel can be replaced.** A host running virtual machines needs kernel security fixes, but rebooting it stops every VM on it. Linux now has a way to boot a new kernel directly from the running one while keeping chosen state, such as VM memory, in place: the Live Update Orchestrator, built on Kexec HandOver. Contribute to it, and measure how long VMs are paused during a kernel update. Two tracks: an open-source track in the Linux kernel and a self-contained track that needs no upstream merge.

**Difficulty: Advanced**

**Skills to start:** C, building and booting Linux kernels, operating-systems basics (memory management, processes), x86 virtualization basics (KVM).

**Why it is worth solving.** Cloud providers patch host kernels constantly, and every reboot either interrupts customers or forces their VMs to be live-migrated away first. The kernel's [Live Update Orchestrator](https://docs.kernel.org/core-api/liveupdate.html) is described as "a kexec-based reboot process that allows a running kernel to be updated … while preserving the state of selected resources", built on [Kexec HandOver](https://docs.kernel.org/core-api/kho/index.html), which passes memory from the old kernel to the new one. It is new code in mainline Linux, with a [user-space interface](https://docs.kernel.org/userspace-api/liveupdate.html) and its own [selftests](https://github.com/torvalds/linux/tree/master/tools/testing/selftests/liveupdate).

**What students learn (technical)**

- How kexec boots a new kernel without firmware, and what normally gets lost
- Passing memory and state across a kernel boundary: Kexec HandOver's serialized state and preserved memory regions
- The Live Update Orchestrator's sessions and file preservation, for example keeping a VM's memfd-backed guest memory
- KVM basics: guest memory, vCPUs, and what a VM needs to resume after the host kernel changes
- Kernel development practice: selftests, kvm-unit-tests, fuzzing with [syzkaller](https://github.com/google/syzkaller), and sending patches to mailing lists ([patch guide](https://docs.kernel.org/process/submitting-patches.html))
- Measuring VM blackout time during a host update, and comparing it with a reboot and with live migration

**Track A: open source (Linux kernel)**

- *Work area, not a fixed issue list.* Live update code lives in [`kernel/liveupdate`](https://github.com/torvalds/linux/tree/master/kernel/liveupdate) and changes steadily (32 mainline commits in May–Jul 2026, 27 in Aug–Oct). Around it, KVM testing is growing: commits to the KVM selftests went from 123 to 193. Kernel work is tracked on mailing lists rather than an issue tracker, so pick a target with the maintainers in month 1.
- *Starting points (2026-11-21):* the [live update selftests](https://github.com/torvalds/linux/tree/master/tools/testing/selftests/liveupdate) (extend coverage, for example more file types or failure cases); [open syzbot KVM bugs](https://syzkaller.appspot.com/upstream/s/kvm) for a first fix; the [KVM mailing list](https://lore.kernel.org/kvm/) for current live update and KVM patch series to review and test.
- *Work:* land one first fix, then develop and submit one improvement to live update or KVM with selftests.
- *Deliverables:* patches submitted (merged if accepted); selftests; blackout-time measurements.

**Track B: self-contained**

- On your own machine, run a VM whose memory is backed by a memfd, preserve it across a live kernel update using the Live Update Orchestrator's user-space interface, and resume it on the new kernel.
- Measure VM blackout time and what state survives, and compare with a normal reboot and with live-migrating the VM to a second host.
- *Deliverables:* the update tooling and scripts; a report on blackout time and preserved state for each method.

**Timeline**

1. Month 1: build and boot custom kernels; land one syzbot fix; read the live update documentation and selftests.
2. Month 2: run the live update selftests; preserve and restore a memfd across kexec.
3. Month 3: preserve a running VM's memory across an update (Track B), or choose an improvement with maintainers (Track A).
4. Months 4–5: develop and submit the improvement with selftests (Track A), or measure blackout time and failure cases (Track B).
5. Month 6: respond to review; write up.

**Industry benchmark.** VM blackout time during a host kernel update, compared with a full reboot and with live migration; the kernel's own live update selftests and [kselftest](https://docs.kernel.org/dev-tools/kselftest.html) and [kvm-unit-tests](https://gitlab.com/kvm-unit-tests/kvm-unit-tests) passing on the changes.

**Team.** One student owns kernel builds and testing, one live update, and one the VM side and measurement. About 15–20 hours a week each.

**Who's hiring**

- *US:* [CoreWeave](https://job-boards.greenhouse.io/coreweave/jobs/4730626006), [Crusoe](https://jobs.ashbyhq.com/Crusoe/96e432f0-e731-4bff-8710-ede762fc2993)
- *India:* [Nutanix](https://in.linkedin.com/jobs/view/senior-member-of-technical-staff-linux-kernel-at-nutanix-4449103812), [Hewlett Packard Enterprise](https://in.linkedin.com/jobs/view/senior-developer-%E2%80%93-virtualization-at-hewlett-packard-enterprise-4492222752)
- *Indian startups in this area:* [Neysa](https://entrackr.com/news/gen-ai-startup-neysa-turns-unicorn-after-blackstone-led-12-bn-funding-11109995), [Yotta](https://inc42.com/features/how-yotta-is-building-its-ai-infra-playbook-to-serve-global-enterprises/)
- *Job listings, November 2026:* distributed systems: US 5,617, India up to 29,100 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: Linux kernel 1.1% → 1.4% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** Very high for Linux kernel, hypervisor and cloud-infrastructure roles; kernel contributions are rare among students. Barrier: very high. One structured way to start is the Linux Foundation's [LFX Mentorship](https://mentorship.lfx.linuxfoundation.org/) program.
