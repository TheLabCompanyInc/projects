# AI agent infrastructure projects

As of 2026-10-31

Each issue link is labeled **Direct** (part of the project work), **Related** (the same code or tool the project uses) or **Starter** (a first contribution to that codebase).

All five projects are from Aramas AI. Their text is used exactly as Aramas AI wrote it; the hardware, benchmark and codebase lines are added.

### 1. CPU Affinity and NUMA-Aware Worker Placement (from Aramas AI)

- Build a scheduler that assigns mock agent workers to CPU cores and NUMA nodes.
- Use Linux CPU affinity, numactl, and memory-intensive test workloads.
- Compare default Linux placement with CPU-pinned and NUMA-local placement.
- **Success:**
  - Deliver reproducible throughput and p95 latency results for all three modes.
- **Difficulty:** Intermediate; **skills to start:** C, C++ or Rust, Linux, threads, CPU cache and memory basics
- **Hardware:**
  - A Linux machine with at least two NUMA nodes, such as a two-socket server or a large cloud instance
  - A laptop has only one NUMA node, so it cannot show the NUMA-local effect; check with `numactl --hardware`
- **Industry benchmark:**
  - [STREAM](https://www.cs.virginia.edu/stream/) memory bandwidth for each placement mode
  - p95 latency recorded with [HdrHistogram](https://github.com/HdrHistogram/HdrHistogram)
- **Codebase and possible PRs:**
  - [numactl](https://github.com/numactl/numactl), [hwloc](https://github.com/open-mpi/hwloc)
  - **Starter:** [hwloc #845 cgroup in another cgroup namespace](https://github.com/open-mpi/hwloc/issues/845)
  - **Starter:** [numactl #248 initialization order change](https://github.com/numactl/numactl/issues/248)

### 2. High-Speed Tool Execution Queue (from Aramas AI)

- Build a queue that sends tool requests from many agents to shared workers.
- Use C++ or Rust with bounded queues and simulated tool operations.
- Compare a mutex-based queue with a bounded ring-buffer queue.
- **Success:**
  - Pass 1 million requests with zero loss and report throughput and p99 latency.
- **Difficulty:** Advanced; **skills to start:** C++ or Rust, multithreading, atomics and memory ordering, Linux
- **Hardware:**
  - A multi-core Linux machine or laptop
- **Industry benchmark:**
  - Throughput and p99 latency compared with established queues: [crossbeam](https://github.com/crossbeam-rs/crossbeam) channels (Rust) and [rigtorp/MPMCQueue](https://github.com/rigtorp/MPMCQueue) (C++)
  - The [LMAX Disruptor](https://lmax-exchange.github.io/disruptor/) ring-buffer design as the reference
- **Codebase and possible PRs:**
  - [crossbeam](https://github.com/crossbeam-rs/crossbeam)
  - **Related:** [#1351 message dropped in a bounded channel after a leaked send](https://github.com/crossbeam-rs/crossbeam/issues/1351)

### 3. Fast Agent State Transfer and Serialization (from Aramas AI)

- Build a library to serialize and transfer agent state between two processes.
- Use JSON, MessagePack, and Protocol Buffers with Unix domain sockets.
- Test state sizes of 4 KB, 64 KB, 1 MB, and 16 MB.
- **Success:**
  - Verify exact state recovery and compare latency, CPU use, and memory use.
- **Difficulty:** Beginner to intermediate; **skills to start:** Python, Rust or C++, sockets and IPC basics, profiling
- **Hardware:**
  - A laptop
- **Industry benchmark:**
  - The method of the open [Rust serialization benchmark](https://github.com/djkoloski/rust_serialization_benchmark): encode time, decode time and size for each format
  - Round-trip equality checked on every transfer
- **Codebase and possible PRs:**
  - [msgpack-python](https://github.com/msgpack/msgpack-python), [Protocol Buffers](https://protobuf.dev/)
  - **Related:** [msgpack-python #703 tuple-key dict packs but cannot be unpacked](https://github.com/msgpack/msgpack-python/issues/703)
  - **Related:** [Rust serialization benchmark #114 add a sparse-data benchmark](https://github.com/djkoloski/rust_serialization_benchmark/issues/114)

### 4. Remote Agent Computer and MCP Server (from Aramas AI)

- Build an MCP server that lets an agent run commands and manage files in a sandbox.
- Use Docker, Python, and an MCP SDK with an authenticated HTTP endpoint.
- Support shell commands, file upload/download, and per-user sandbox IDs.
- **Success:**
  - Run 100 isolated tool sessions without cross-user file access.
- **Difficulty:** Intermediate; **skills to start:** Python, Docker, Linux shell, HTTP and auth basics, async code
- **Hardware:**
  - A laptop with Docker
- **Industry benchmark:**
  - The Model Context Protocol (MCP) [authorization specification](https://modelcontextprotocol.io/specification/2025-06-18/basic/authorization), tested with [MCP Inspector](https://github.com/modelcontextprotocol/inspector)
  - Cross-user isolation tests that try to read and write other users' files, compared with the design of [E2B](https://github.com/e2b-dev/E2B), an open-source agent sandbox
- **Codebase and possible PRs:**
  - [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
  - **Direct:** [#3283 authentication in the high-level MCP server](https://github.com/modelcontextprotocol/python-sdk/issues/3283)
  - **Direct:** [#3769 response to a request with no authorization header](https://github.com/modelcontextprotocol/python-sdk/issues/3769)
  - **Related:** [E2B #2056 sandbox killed instead of paused on timeout](https://github.com/e2b-dev/E2B/issues/2056)

### 5. Firecracker Micro-VM Lifecycle Manager (from Aramas AI)

- Build a Linux service to create, start, stop, and delete Firecracker micro-VMs.
- Use public Firecracker APIs, a prepared kernel, and a minimal root filesystem.
- Measure boot time, memory use, and simultaneous VM starts.
- **Success:**
  - Start 20 micro-VMs, complete health checks, and report p50/p95 boot time.
- **Difficulty:** Advanced; **skills to start:** Linux administration, KVM, TAP and bridge networking, Rust, Go or Python
- **Hardware:**
  - A Linux host with KVM (bare metal, or a cloud instance that exposes `/dev/kvm`); Firecracker does not run on macOS
- **Industry benchmark:**
  - Firecracker's [specification](https://github.com/firecracker-microvm/firecracker/blob/main/SPECIFICATION.md): at most 125 ms from the start request to the guest's init process, and at most 5 MiB of memory overhead per VM manager
  - The design paper, [Firecracker (NSDI 2020)](https://www.usenix.org/conference/nsdi20/presentation/agache)
- **Codebase and possible PRs:**
  - [Firecracker](https://github.com/firecracker-microvm/firecracker)
  - **Starter:** [#1190 run the jailer with fewer capabilities](https://github.com/firecracker-microvm/firecracker/issues/1190)
  - **Starter:** [#6352 virtio-net multiqueue support](https://github.com/firecracker-microvm/firecracker/issues/6352)
