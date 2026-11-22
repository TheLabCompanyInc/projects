# Micro-VM sandboxes for agents: fast start, density and snapshot restore with Firecracker

**12 weeks · Linux host with KVM.** An AI agent that writes and runs code needs a sandbox: a place where untrusted code cannot reach the host or other users. A micro-VM gives each sandbox its own kernel behind hardware virtualization, which isolates more strongly than a container. It must still start in a fraction of a second, use little memory so hundreds fit on one host, and resume from a snapshot when the agent returns. Firecracker is the open-source virtual machine monitor built for this. Work on its isolation, snapshot and performance code, and measure boot time, restore time and per-VM memory. Two tracks: an open-source track in Firecracker and a self-contained track that needs no upstream merge.

**Difficulty: Advanced**

**Skills to start:** Rust or Go, Linux administration, operating-systems basics (virtual memory, processes, system calls), basic networking (TAP devices, bridges).

**Why it is worth solving.** Agent and serverless platforms across the industry run untrusted code in micro-VMs or user-space kernels. Firecracker runs AWS Lambda and Fargate ([NSDI 2020](https://www.usenix.org/conference/nsdi20/presentation/agache)), Fly.io machines ([architecture](https://fly.io/docs/reference/architecture/)), Vercel Sandbox ([docs](https://vercel.com/docs/vercel-sandbox)) and E2B's agent sandboxes, which "resume from a snapshot" ([e2b-dev/runtime](https://github.com/e2b-dev/runtime)). Other platforms make the same trade-off with other tools. Modal's sandboxes use [gVisor](https://modal.com/docs/guide/sandboxes), and the Kubernetes [agent-sandbox](https://github.com/kubernetes-sigs/agent-sandbox) project hands isolation to gVisor or Kata Containers. Snapshot restore is how these systems hide boot time. Lambda SnapStart restores a snapshot of an initialized environment's memory and disk ([docs](https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html)). The hard parts are memory density, restore latency, restoring many clones from one snapshot safely, and keeping isolation strong while doing all three.

**What students learn (technical)**

- How a virtual machine monitor uses KVM: guest memory, vCPUs, virtio devices and the boot path ([KVM API](https://docs.kernel.org/virt/kvm/api.html))
- Sandbox isolation in depth: the [jailer](https://github.com/firecracker-microvm/firecracker/blob/main/docs/jailer.md) (chroot, namespaces, cgroups, seccomp), host hardening ([production host setup](https://github.com/firecracker-microvm/firecracker/blob/main/docs/prod-host-setup.md)), and side channels between VMs on SMT siblings ([core scheduling](https://docs.kernel.org/admin-guide/hw-vuln/core-scheduling.html))
- Snapshot and restore: full and diff snapshots, snapshot compatibility across hosts ([snapshot support](https://github.com/firecracker-microvm/firecracker/blob/main/docs/snapshotting/snapshot-support.md))
- Lazy memory restore with [userfaultfd](https://docs.kernel.org/admin-guide/mm/userfaultfd.html) ([page faults on resume](https://github.com/firecracker-microvm/firecracker/blob/main/docs/snapshotting/handling-page-faults-on-snapshot-resume.md)) and working-set prefetching ([REAP](https://arxiv.org/abs/2101.09355))
- Cloning many VMs from one snapshot, and why each clone needs fresh randomness and identity ([entropy for clones](https://github.com/firecracker-microvm/firecracker/blob/main/docs/snapshotting/random-for-clones.md))
- Memory density: per-VM overhead, [ballooning](https://github.com/firecracker-microvm/firecracker/blob/main/docs/ballooning.md) and page sharing ([KSM](https://docs.kernel.org/admin-guide/mm/ksm.html))
- Measuring boot latency, restore latency and memory as percentiles under concurrent starts

**Track A: open source (Firecracker)**

- *Work area, not a fixed issue list.* Firecracker is growing. Issues and pull requests not written by bots went from 186 (May–Jul 2026) to 257 (Aug–Oct), and issues alone from 11 to 21. 24 open issues had no assignee on 2026-11-21. Many are labelled "Parked": maintainers welcome contributions but will not schedule the work themselves, so propose a design on the issue before writing code. Pick and announce yours in week 1.
- *Example open, unassigned issues (2026-11-21):* [#4566 core scheduling for vCPU threads](https://github.com/firecracker-microvm/firecracker/issues/4566) · [#2985 test snapshot restore across CPUs with different TSC frequencies](https://github.com/firecracker-microvm/firecracker/issues/2985) · [#410 epoll overhead while I/O rate limiting is in effect](https://github.com/firecracker-microvm/firecracker/issues/410) · [#6281 define how a failed virtio device reset is handled](https://github.com/firecracker-microvm/firecracker/issues/6281) · [#6386 64k page size guest kernel builds on aarch64](https://github.com/firecracker-microvm/firecracker/issues/6386)
- *Alternate:* Firecracker's pool is small and mostly parked. [Kata Containers](https://github.com/kata-containers/kata-containers), which runs container workloads inside lightweight VMs and can use Firecracker or Cloud Hypervisor underneath, is also growing (529 issues and pull requests in May–Jul 2026 against 631 in Aug–Oct) and suits teams that want more issues to choose from.
- *Work:* take two or three issues to merged pull requests with integration tests. For performance issues such as #410 or #4566, measure with Firecracker's [performance tests](https://github.com/firecracker-microvm/firecracker/tree/main/tests/integration_tests/performance) before and after.
- *Deliverables:* merged fixes with tests; before-and-after boot, restore or throughput measurements.

**Track B: self-contained**

- Build a sandbox manager service in Rust, Go or Python on the public Firecracker API. It should create, start, stop and delete micro-VMs, each in the jailer with its own TAP device. It should run health checks over vsock or the network.
- Start 20 micro-VMs at once and report p50 and p95 boot time and per-VM memory. Then add snapshot restore: restore one VM from a full snapshot, then fan out 20 clones from one snapshot. Compare eager loading with lazy loading through a userfaultfd handler, and give every clone fresh entropy and a unique network identity.
- Push density: find how many idle sandboxes fit on the host with ballooning and KSM, and what that costs in restore latency.
- *Deliverables:* the service with tests; a report on cold-boot against restore latency (p50, p95, p99), per-VM memory and VMs per host, compared with the Firecracker specification.

**Timeline**

Twelve weeks rather than eight: Track A issues are parked and need a design agreed on the issue before a pull request, and Track B adds snapshot restore, cloning and density work to the basic lifecycle service.

1. Weeks 1–2: boot a micro-VM by hand ([getting started](https://github.com/firecracker-microvm/firecracker/blob/main/docs/getting-started.md)), run it under the jailer, take and restore a snapshot; run the boot-time test from the [test framework](https://github.com/firecracker-microvm/firecracker/blob/main/tests/README.md).
2. Weeks 3–4: post designs on the chosen issues (Track A) or build create/start/stop/delete with networking and health checks (Track B).
3. Weeks 5–9: fix the chosen issues with tests (Track A) or add concurrent starts, snapshot restore, clone fan-out and userfaultfd loading (Track B).
4. Weeks 10–11: measure boot, restore and memory at several VM counts.
5. Week 12: write up.

**Industry benchmark.** The Firecracker [specification](https://github.com/firecracker-microvm/firecracker/blob/main/SPECIFICATION.md): for a 1 vCPU, 128 MiB guest, at most 125 ms from the InstanceStart call to the guest's `/sbin/init`, and at most 5 MiB of memory overhead for the VMM threads, both checked in CI. Measure with Firecracker's own [boot-time](https://github.com/firecracker-microvm/firecracker/blob/main/tests/integration_tests/performance/test_boottime.py), [memory-overhead](https://github.com/firecracker-microvm/firecracker/blob/main/tests/integration_tests/performance/test_memory_overhead.py), [snapshot-restore latency](https://github.com/firecracker-microvm/firecracker/blob/main/tests/integration_tests/performance/test_snapshot.py) and [concurrency](https://github.com/firecracker-microvm/firecracker/blob/main/tests/integration_tests/performance/test_concurrency.py) tests, and report percentiles, not averages.

**Team.** One student owns the host setup, jailer and networking, one the fixes or the sandbox manager, and one measurement. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Anthropic](https://job-boards.greenhouse.io/anthropic/jobs/5440427008), [E2B](https://jobs.ashbyhq.com/e2b/98c4b5ca-05c0-4456-9b86-78fa4922d448), [CoreWeave](https://job-boards.greenhouse.io/coreweave/jobs/4710738006)
- *India:* [Everpure](https://job-boards.greenhouse.io/purestorage/jobs/8401469), [Zscaler](https://job-boards.greenhouse.io/zscaler/jobs/5279075007)
- *Indian startups in this area:* [Composio](https://entrackr.com/news/agentic-ai-startup-composio-raises-25-mn-led-by-lightspeed-9525112), [Vorflux](https://inc42.com/buzz/former-rippling-cofounder-prasanna-sankar-raises-15-mn-for-vorflux-after-0xppl-shutdown/)
- *Job listings, November 2026:* Rust: US 1,827, India 121; distributed systems: US 5,617, India up to 29,100 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: AI agents 10.6% → 20.3% and Rust 7.5% → 8.5% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for sandboxing, virtualization and agent-infrastructure roles. Barrier: high (KVM, Linux internals and Rust).
