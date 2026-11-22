# AI agent infrastructure projects: student guide

As of 2026-11-21

Five project specifications for teams of three students, each 12 weeks. Each project works in a growing open-source area of the infrastructure under AI agents: where agent workers run, how tool calls are queued, how agent state is paused and resumed, and how agents get a safe computer of their own. Each has two tracks: an open-source track that lands fixes upstream, and a self-contained track that needs no upstream merge. Each is measured against an industry benchmark.

## The problem worth solving

AI agents run code, call tools and keep state across long sessions. Each step needs a fast, safe place to run, and the infrastructure underneath decides how many agents a machine can serve, how quickly they respond, and whether one user's agent can reach another's data.

- **Placement and queuing decide throughput and tail latency.** Many small, bursty agent workers share servers and tool pools (projects 1, 2).
- **Long-running agents must pause and resume exactly,** in their own process or as a whole frozen process (project 3).
- **Agents that run code need isolation.** Authenticated MCP servers, hardened containers and micro-VMs keep users apart while starting fast and packing densely (projects 4, 5).

## Projects

1. [CPU affinity and NUMA-aware placement of agent workers](01-numa-worker-placement.md) · Intermediate · Linux with KVM, plus a NUMA machine for final runs · Track A: NRI Plugins · STREAM, tail latency
2. [Tool execution queues for AI agents](02-tool-execution-queue.md) · Advanced · laptop or multi-core Linux · Track A: Hatchet · OpenMessaging Benchmark method, zero lost requests
3. [Pausing, moving and resuming long-running agents](03-agent-state-transfer.md) · Beginner to intermediate · Linux laptop or VM · Track A: CRIU · CRIU ZDTM suite, serialization benchmark metrics
4. [Remote agent computer: an authenticated MCP server with isolated sandboxes](04-remote-agent-computer-mcp.md) · Intermediate · laptop with Docker · Track A: Kubernetes agent-sandbox · MCP conformance tests, OWASP MCP Top 10
5. [Micro-VM sandboxes for agents with Firecracker](05-firecracker-sandboxes.md) · Advanced · Linux host with KVM · Track A: Firecracker · Firecracker specification (125 ms boot, 5 MiB overhead)

Each project file lists what students learn, both tracks, a timeline, the benchmark, companies hiring in the US and India, and job-listing counts.

## Getting started

1. **Pick issues in week 1.** Example issues in each project were open and unassigned on 2026-11-21. They are examples; choose current ones with the maintainers.
2. **Check each project's contribution rules.** Some projects require an issue to be accepted or assigned before a pull request, and some require AI use to be disclosed.
3. **Talk to maintainers first.** Comment on the issue before writing code, so a maintainer expects the pull request.

## How hiring managers will judge the work

- **Bring:** merged pull requests with your names, results with the exact command to reproduce them, and a short write-up of what did not work.
- **Prepare to explain:** what happens to an agent's request when a worker crashes mid-call, and how your design keeps one user's agent away from another's data.
