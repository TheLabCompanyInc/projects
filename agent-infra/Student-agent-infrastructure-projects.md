# AI agent infrastructure projects: student guide

As of 2026-10-31

Each issue link is labeled **Direct** (part of the project work), **Related** (the same code or tool the project uses) or **Starter** (a first contribution to that codebase).

This guide contains five project specifications for teams of three students. All five are from Aramas AI. Each project's specification is reproduced exactly as Aramas AI wrote it; the tools, timeline, benchmark and codebase sections are added. The suggested duration for each is 8 weeks.

## The problem worth solving

AI agents run code, call tools and keep state across long sessions. Each step needs a fast, safe place to run, and the infrastructure underneath decides how many agents a machine can serve and how quickly.

- **Frontier labs hire for this.** Anthropic's Sandboxing team builds "the isolation layer" behind every time Claude runs code or uses a computer, and asks for Rust, C, C++ or Go; KVM, QEMU, Firecracker, gVisor or runc; and Linux namespaces, cgroups, scheduling and memory management ([posting](https://job-boards.greenhouse.io/anthropic/jobs/5440427008)). Its Managed Agents team builds "sandbox orchestration, streaming, scheduling, and multi-tenant isolation" ([posting](https://job-boards.greenhouse.io/anthropic/jobs/5395767008)). OpenAI's Agent Infrastructure team asks for "Kata, Firecracker, gVisor, Sysbox" ([posting](https://jobs.ashbyhq.com/openai/c1316397-25bb-4add-9e9d-0e3ea8ba929a)).
- **Sandbox companies hire for this.** Modal runs "production-ready sandboxes at scale" and asks for Linux kernel, file system and container knowledge and performance engineering ([posting](https://jobs.ashbyhq.com/modal/9b33ebe7-e829-4f03-97ba-5c94dbd7daf6)). E2B, an open-source agent sandbox, hires platform engineers ([posting](https://jobs.ashbyhq.com/e2b/c8c15520-cfd9-4b04-a902-e60a098aa96c)).

## At a glance

| Project | Duration | Difficulty | Hardware | Language | Industry benchmark |
| --- | --- | --- | --- | --- | --- |
| 1. CPU Affinity and NUMA-Aware Worker Placement | 8 weeks | Intermediate | Linux machine with two NUMA nodes | C, C++ or Rust | STREAM; p95 latency |
| 2. High-Speed Tool Execution Queue | 8 weeks | Advanced | Multi-core Linux machine | C++ or Rust | Compared with crossbeam and MPMCQueue; p99 latency |
| 3. Fast Agent State Transfer and Serialization | 8 weeks | Beginner to intermediate | Laptop | Python, Rust or C++ | Rust serialization benchmark method |
| 4. Remote Agent Computer and MCP Server | 8 weeks | Intermediate | Laptop with Docker | Python | MCP authorization specification; isolation tests |
| 5. Firecracker Micro-VM Lifecycle Manager | 8 weeks | Advanced | Linux host with KVM | Rust, Go or Python | Firecracker specification (125 ms boot) |

## Project 1 — CPU Affinity and NUMA-Aware Worker Placement (from Aramas AI)

**8 weeks · Linux machine with at least two NUMA nodes.**

**Difficulty:** Intermediate · **Skills to start:** C, C++ or Rust, Linux, threads, CPU cache and memory basics.

**Aramas AI specification**, reproduced without changes:

> Build a scheduler that assigns mock agent workers to CPU cores and NUMA nodes.
> Use Linux CPU affinity, numactl, and memory-intensive test workloads.
> Compare default Linux placement with CPU-pinned and NUMA-local placement.
> Success: Deliver reproducible throughput and p95 latency results for all three modes.

**Why it is worth solving.** On servers with several memory nodes (NUMA), a worker that reads memory attached to another socket runs more slowly. Anthropic's Sandboxing role asks for "Linux resource management, including namespaces, cgroups, scheduling, and memory management" ([posting](https://job-boards.greenhouse.io/anthropic/jobs/5440427008)). In Bengaluru, AMD's performance engineers "configure and tune NUMA, HugePages, SMT … CPU isolation, scheduler settings" ([posting](https://in.linkedin.com/jobs/view/4413628189)), and Qualcomm's server performance team characterizes "CPU, cache, memory, NUMA, and I/O behavior" ([posting](https://in.linkedin.com/jobs/view/4415066986)).

**Hardware and tools**

- A Linux machine with at least two NUMA nodes, such as a two-socket server or a large cloud instance. A laptop has one NUMA node, so it cannot show the NUMA-local effect; check with `numactl --hardware`.
- Where to find a NUMA machine:
  - **College compute cluster or lab server.** Cluster compute nodes are almost always two-socket servers. Ask the department or the HPC team for a node.
  - **India:** National Supercomputing Mission systems such as PARAM Rudra accept proposals for compute time from academic institutions and registered startups ([NSM](https://nsmindia.in/)). Students usually get an account through a faculty member's approved project ([PARAM Rudra access policy](https://newweb.bose.res.in/paramrudra/policy.html)).
  - **US:** [CloudLab](https://www.cloudlab.us/) and [Chameleon](https://www.chameleoncloud.org/) are NSF-funded testbeds that give researchers and educators bare-metal servers. [ACCESS](https://allocations.access-ci.org/project-types) offers small "Explore" allocations suited to graduate student projects.
  - **Cloud:** the largest instance size in a family, or a "metal" instance, usually spans two sockets. A few hours is enough for the final runs.
  - **Single-socket AMD EPYC or Threadripper:** these can expose several NUMA nodes through a BIOS setting (NPS2 or NPS4).
- Without a NUMA machine, build and test on a laptop: Linux's `numa=fake=` boot option, or a QEMU/KVM virtual machine with several virtual NUMA nodes, makes numactl and the scheduler behave as if the nodes were real. All memory is still equally fast, so the final NUMA-local measurements need real hardware.
- [sched_setaffinity](https://man7.org/linux/man-pages/man2/sched_setaffinity.2.html), [numactl](https://man7.org/linux/man-pages/man8/numactl.8.html), [hwloc](https://github.com/open-mpi/hwloc) for the machine's layout, Linux `perf`, [STREAM](https://www.cs.virginia.edu/stream/), [HdrHistogram](https://github.com/HdrHistogram/HdrHistogram)

**Timeline**

1. Weeks 1–2: map the machine's cores and NUMA nodes with hwloc; run STREAM on each node and across nodes.
2. Weeks 3–4: build the mock agent workers and a memory-heavy workload; record throughput and latency with default placement.
3. Weeks 5–6: add CPU-pinned and NUMA-local placement to the scheduler.
4. Week 7: repeat every run several times and confirm the results are reproducible; use `perf` to show remote memory access.
5. Week 8: write up the results.

**Team.** One student owns the scheduler, one the workloads, and one measurement and analysis. Each student spends about 12–15 hours a week.

**Deliverables.** The scheduler, a reproducible benchmark script, and throughput and p95 latency for the three modes.

**Codebase and possible PRs.** [numactl](https://github.com/numactl/numactl) · [hwloc](https://github.com/open-mpi/hwloc) · **Starter:** [hwloc #845 cgroup in another cgroup namespace](https://github.com/open-mpi/hwloc/issues/845) · **Starter:** [numactl #248 initialization order change](https://github.com/numactl/numactl/issues/248)

**Job fit.** Medium-high technical depth. It suits performance-engineering and infrastructure roles. Barrier: medium (access to a NUMA machine).

## Project 2 — High-Speed Tool Execution Queue (from Aramas AI)

**8 weeks · multi-core Linux machine.**

**Difficulty:** Advanced · **Skills to start:** C++ or Rust, multithreading, atomics and memory ordering, Linux.

**Aramas AI specification**, reproduced without changes:

> Build a queue that sends tool requests from many agents to shared workers.
> Use C++ or Rust with bounded queues and simulated tool operations.
> Compare a mutex-based queue with a bounded ring-buffer queue.
> Success: Pass 1 million requests with zero loss and report throughput and p99 latency.

**Why it is worth solving.** When many agents share a pool of tool workers, the queue between them can limit throughput and add latency spikes. Bounded ring buffers are the standard low-latency design ([LMAX Disruptor](https://lmax-exchange.github.io/disruptor/)). Anthropic's Managed Agents team builds "scheduling, and multi-tenant isolation" where "reliability, latency, and cost efficiency are product features" ([posting](https://job-boards.greenhouse.io/anthropic/jobs/5395767008)). In India, low-latency Rust roles ask for "lock-free structures, zero-allocation design" ([posting](https://in.linkedin.com/jobs/view/4436674620)).

**Hardware and tools**

- A multi-core Linux machine or laptop
- C++ or Rust; [crossbeam](https://github.com/crossbeam-rs/crossbeam) and [rigtorp/MPMCQueue](https://github.com/rigtorp/MPMCQueue) as reference queues; [HdrHistogram](https://github.com/HdrHistogram/HdrHistogram) for p99 latency; ThreadSanitizer or loom for concurrency bugs

**Timeline**

1. Weeks 1–2: build the mutex-based queue and the simulated tool workers; count every request end to end.
2. Weeks 3–4: build the bounded ring-buffer queue.
3. Week 5: test both under ThreadSanitizer, and confirm zero loss over 1 million requests.
4. Weeks 6–7: measure throughput and p99 latency as the numbers of agents and workers grow; compare with crossbeam or MPMCQueue.
5. Week 8: write up the results.

**Team.** One student owns each queue, and one owns testing and benchmarks. Each student spends about 12–15 hours a week.

**Deliverables.** Two queues, a correctness test with zero loss over 1 million requests, and throughput and p99 latency results.

**Codebase and possible PRs.** [crossbeam](https://github.com/crossbeam-rs/crossbeam) · **Related:** [#1351 message dropped in a bounded channel after a leaked send](https://github.com/crossbeam-rs/crossbeam/issues/1351)

**Job fit.** Medium-high technical depth. It suits low-latency systems and infrastructure roles. Barrier: medium (concurrency in C++ or Rust).

## Project 3 — Fast Agent State Transfer and Serialization (from Aramas AI)

**8 weeks · laptop.**

**Difficulty:** Beginner to intermediate · **Skills to start:** Python, Rust or C++, sockets and IPC basics, profiling.

**Aramas AI specification**, reproduced without changes:

> Build a library to serialize and transfer agent state between two processes.
> Use JSON, MessagePack, and Protocol Buffers with Unix domain sockets.
> Test state sizes of 4 KB, 64 KB, 1 MB, and 16 MB.
> Success: Verify exact state recovery and compare latency, CPU use, and memory use.

**Why it is worth solving.** Long-running agents must be paused, moved and resumed, so their state must be saved and restored quickly and exactly. Anthropic's Managed Agents team builds "durable session and event storage" and "state management" ([posting](https://job-boards.greenhouse.io/anthropic/jobs/5395767008)). In India, Persistent Systems asks for "Google Protocol Buffers including schema design and version management" and "serialization strategies for distributed systems" ([posting](https://in.linkedin.com/jobs/view/4485136316)).

**Hardware and tools**

- A laptop (Linux or macOS)
- Python, Rust or C++; JSON, [MessagePack](https://github.com/msgpack/msgpack-python), [Protocol Buffers](https://protobuf.dev/); Unix domain sockets; the [Rust serialization benchmark](https://github.com/djkoloski/rust_serialization_benchmark) as the method reference

**Timeline**

1. Weeks 1–2: define a realistic agent state (messages, tool results, files) and generate it at 4 KB, 64 KB, 1 MB and 16 MB.
2. Weeks 3–4: implement the three formats and the Unix-socket transfer; check exact recovery of every state.
3. Weeks 5–6: measure latency, CPU use and memory use for each format and size.
4. Week 7: test edge cases (binary data, large integers, Unicode, schema changes).
5. Week 8: write up the results and a recommendation for each state size.

**Team.** One student owns the library, one the transfer layer, and one benchmarks and correctness tests. Each student spends about 12–15 hours a week.

**Deliverables.** The library, an exact-recovery test suite, and a comparison table for the three formats and four sizes.

**Codebase and possible PRs.** [msgpack-python](https://github.com/msgpack/msgpack-python) · **Related:** [msgpack-python #703 tuple-key dict packs but cannot be unpacked](https://github.com/msgpack/msgpack-python/issues/703) · **Related:** [Rust serialization benchmark #114 add a sparse-data benchmark](https://github.com/djkoloski/rust_serialization_benchmark/issues/114)

**Job fit.** Medium technical depth. It is the easiest of the five and a good first systems project. Barrier: low.

## Project 4 — Remote Agent Computer and MCP Server (from Aramas AI)

**8 weeks · laptop with Docker.**

**Difficulty:** Intermediate · **Skills to start:** Python, Docker, Linux shell, HTTP and auth basics, async code.

**Aramas AI specification**, reproduced without changes:

> Build an MCP server that lets an agent run commands and manage files in a sandbox.
> Use Docker, Python, and an MCP SDK with an authenticated HTTP endpoint.
> Support shell commands, file upload/download, and per-user sandbox IDs.
> Success: Run 100 isolated tool sessions without cross-user file access.

**Why it is worth solving.** Agents that run code need a remote computer that keeps each user's work separate. The Model Context Protocol (MCP) is the standard way to give agents tools, and its [authorization specification](https://modelcontextprotocol.io/specification/2025-06-18/basic/authorization) defines how HTTP servers authenticate clients. Anthropic's Agent Runtime Platform team builds "secure, credential-managed environments where agents do real engineering" ([posting](https://job-boards.greenhouse.io/anthropic/jobs/5316593008)). [E2B](https://github.com/e2b-dev/E2B) is an open-source example of this kind of sandbox.

**Hardware and tools**

- A laptop with Docker
- Python, the [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk), [MCP Inspector](https://github.com/modelcontextprotocol/inspector), Docker; seccomp profiles and user namespaces for hardening

**Timeline**

1. Weeks 1–2: build an MCP server over HTTP with authentication; test it with MCP Inspector.
2. Weeks 3–4: add per-user Docker sandboxes with shell commands and file upload and download.
3. Week 5: harden the containers (no privileges, resource limits, read-only base image, seccomp).
4. Weeks 6–7: run 100 concurrent sessions and an attack suite that tries to reach other users' files, the host and the network.
5. Week 8: write up the results and a threat model.

**Team.** One student owns the MCP server and authentication, one the sandboxes, and one load and security testing. Each student spends about 12–15 hours a week.

**Deliverables.** The MCP server, a threat model, and results from 100 isolated sessions with zero cross-user access.

**Codebase and possible PRs.** [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) · **Direct:** [#3283 authentication in the high-level MCP server](https://github.com/modelcontextprotocol/python-sdk/issues/3283) · **Direct:** [#3769 response to a request with no authorization header](https://github.com/modelcontextprotocol/python-sdk/issues/3769) · **Related:** [E2B #2056 sandbox killed instead of paused on timeout](https://github.com/e2b-dev/E2B/issues/2056)

**Job fit.** Medium-high technical depth. It suits agent-platform and security roles. Barrier: low to medium.

## Project 5 — Firecracker Micro-VM Lifecycle Manager (from Aramas AI)

**8 weeks · Linux host with KVM.**

**Difficulty:** Advanced · **Skills to start:** Linux administration, KVM, TAP and bridge networking, Rust, Go or Python.

**Aramas AI specification**, reproduced without changes:

> Build a Linux service to create, start, stop, and delete Firecracker micro-VMs.
> Use public Firecracker APIs, a prepared kernel, and a minimal root filesystem.
> Measure boot time, memory use, and simultaneous VM starts.
> Success: Start 20 micro-VMs, complete health checks, and report p50/p95 boot time.

**Why it is worth solving.** Firecracker runs AWS Lambda and many agent sandboxes, because a micro-VM isolates code more strongly than a container and still starts quickly ([NSDI 2020 paper](https://www.usenix.org/conference/nsdi20/presentation/agache)). Its [specification](https://github.com/firecracker-microvm/firecracker/blob/main/SPECIFICATION.md) promises at most 125 ms from the start request to the guest's init process, and at most 5 MiB of memory overhead per VM manager. Anthropic's Sandboxing team works on "microVMs … including snapshot and restore" and on "reducing per-sandbox memory overhead" ([posting](https://job-boards.greenhouse.io/anthropic/jobs/5440427008)), and OpenAI's Agent Infrastructure team names Firecracker ([posting](https://jobs.ashbyhq.com/openai/c1316397-25bb-4add-9e9d-0e3ea8ba929a)).

**Hardware and tools**

- A Linux host with KVM (bare metal, or a cloud instance that exposes `/dev/kvm`); Firecracker does not run on macOS. Most Linux desktops and laptops with virtualization enabled in the BIOS work, and the NUMA sources listed in project 1 also provide bare-metal Linux servers.
- [Firecracker](https://github.com/firecracker-microvm/firecracker) and its [getting-started guide](https://github.com/firecracker-microvm/firecracker/blob/main/docs/getting-started.md); Rust, Go or Python for the service

**Timeline**

1. Weeks 1–2: boot one micro-VM by hand with a prepared kernel and root filesystem.
2. Weeks 3–4: build the service: create, start, stop and delete through the Firecracker API, with networking and health checks.
3. Week 5: start 20 micro-VMs at once and record p50 and p95 boot time and memory use.
4. Weeks 6–7: compare boot time with the specification's 125 ms target and reduce it (smaller kernel, snapshot restore).
5. Week 8: write up the results.

**Team.** One student owns the service and API, one images and networking, and one measurement. Each student spends about 12–15 hours a week.

**Deliverables.** The lifecycle service, boot-time and memory results for 20 simultaneous micro-VMs, and a comparison with the Firecracker specification.

**Codebase and possible PRs.** [Firecracker](https://github.com/firecracker-microvm/firecracker) · **Starter:** [#1190 run the jailer with fewer capabilities](https://github.com/firecracker-microvm/firecracker/issues/1190) · **Starter:** [#6352 virtio-net multiqueue support](https://github.com/firecracker-microvm/firecracker/issues/6352)

**Job fit.** High technical depth. It matches the sandboxing roles at Anthropic, OpenAI and Modal most closely. Barrier: medium-high (Linux and virtualization).

## Demand

- **US:** Anthropic ([Sandboxing](https://job-boards.greenhouse.io/anthropic/jobs/5440427008), [Managed Agents](https://job-boards.greenhouse.io/anthropic/jobs/5395767008), [Agent Runtime Platform](https://job-boards.greenhouse.io/anthropic/jobs/5316593008)), OpenAI ([Agent Infrastructure](https://jobs.ashbyhq.com/openai/c1316397-25bb-4add-9e9d-0e3ea8ba929a)), Modal ([Systems](https://jobs.ashbyhq.com/modal/9b33ebe7-e829-4f03-97ba-5c94dbd7daf6)) and E2B ([Platform Engineer](https://jobs.ashbyhq.com/e2b/c8c15520-cfd9-4b04-a902-e60a098aa96c)).
- **India:** AMD ([performance, NUMA](https://in.linkedin.com/jobs/view/4413628189)) and Qualcomm ([server performance](https://in.linkedin.com/jobs/view/4415066986)) in Bengaluru, Persistent Systems ([Protocol Buffers](https://in.linkedin.com/jobs/view/4485136316)), and Antier ([low-latency Rust](https://in.linkedin.com/jobs/view/4436674620)). No India postings for Firecracker or MCP sandbox work were found at the time of writing, so projects 4 and 5 lead mainly to US and remote roles.

## How hiring managers will judge your project

| Project | What it shows | Judge it by |
| --- | --- | --- |
| 1. NUMA placement | Linux scheduling and memory | Reproducible throughput and p95 for three modes |
| 2. Tool queue | Concurrency | Zero loss over 1 million requests; p99 latency |
| 3. State transfer | Data formats and IPC | Exact recovery; latency, CPU and memory per format |
| 4. MCP sandbox server | Agent tooling and isolation | 100 isolated sessions; attack-suite results |
| 5. Firecracker manager | Virtualization | p50 and p95 boot time against the 125 ms target |

- **Bring:** a public repository, results with the exact command to reproduce them, and a short write-up of what did not work.
- **For Aramas AI:** report results against the success line in each specification.

## Sources

Every link below was opened and checked on 2026-10-31, and each arXiv ID was matched to its paper title. Issues and pull requests are linked in each project's codebase section.

**Postings**

- US: [Anthropic Sandboxing](https://job-boards.greenhouse.io/anthropic/jobs/5440427008) · [Anthropic Managed Agents](https://job-boards.greenhouse.io/anthropic/jobs/5395767008) · [Anthropic Agent Runtime Platform](https://job-boards.greenhouse.io/anthropic/jobs/5316593008) · [OpenAI Agent Infrastructure](https://jobs.ashbyhq.com/openai/c1316397-25bb-4add-9e9d-0e3ea8ba929a) · [Modal Systems](https://jobs.ashbyhq.com/modal/9b33ebe7-e829-4f03-97ba-5c94dbd7daf6) · [E2B Platform Engineer](https://jobs.ashbyhq.com/e2b/c8c15520-cfd9-4b04-a902-e60a098aa96c)
- India: [AMD performance, Bengaluru](https://in.linkedin.com/jobs/view/4413628189) · [Qualcomm server performance, Bengaluru](https://in.linkedin.com/jobs/view/4415066986) · [Persistent Systems](https://in.linkedin.com/jobs/view/4485136316) · [Antier](https://in.linkedin.com/jobs/view/4436674620)

**Benchmarks and specifications**

- [STREAM](https://www.cs.virginia.edu/stream/) · [HdrHistogram](https://github.com/HdrHistogram/HdrHistogram) · [LMAX Disruptor](https://lmax-exchange.github.io/disruptor/) · [Rust serialization benchmark](https://github.com/djkoloski/rust_serialization_benchmark)
- [MCP authorization specification](https://modelcontextprotocol.io/specification/2025-06-18/basic/authorization) · [MCP Inspector](https://github.com/modelcontextprotocol/inspector) · [Firecracker specification](https://github.com/firecracker-microvm/firecracker/blob/main/SPECIFICATION.md) · [Firecracker, NSDI 2020](https://www.usenix.org/conference/nsdi20/presentation/agache)

**Tools**

- [sched_setaffinity](https://man7.org/linux/man-pages/man2/sched_setaffinity.2.html) · [numactl manual](https://man7.org/linux/man-pages/man8/numactl.8.html) · [numactl](https://github.com/numactl/numactl) · [hwloc](https://github.com/open-mpi/hwloc) · [crossbeam](https://github.com/crossbeam-rs/crossbeam) · [rigtorp/MPMCQueue](https://github.com/rigtorp/MPMCQueue)
- [msgpack-python](https://github.com/msgpack/msgpack-python) · [Protocol Buffers](https://protobuf.dev/) · [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) · [E2B](https://github.com/e2b-dev/E2B) · [Firecracker](https://github.com/firecracker-microvm/firecracker) · [Firecracker getting started](https://github.com/firecracker-microvm/firecracker/blob/main/docs/getting-started.md)

**Compute access**

- India: [National Supercomputing Mission](https://nsmindia.in/) · [PARAM Rudra access policy](https://newweb.bose.res.in/paramrudra/policy.html)
- US: [CloudLab](https://www.cloudlab.us/) · [Chameleon](https://www.chameleoncloud.org/) · [ACCESS allocations](https://allocations.access-ci.org/project-types)
