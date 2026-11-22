# Pausing, moving and resuming long-running agents: state serialization and checkpoint/restore

**12 weeks · Linux laptop or VM.** An AI agent that runs for hours builds up state: its conversation, tool results, approvals it is waiting on, open files and network connections. To pause it, move it to another machine and resume it exactly, that state has to be saved and restored without losing anything. There are two ways to do it. The agent can serialize its own state (application-level), or the operating system can freeze the whole process and copy its memory, files and sockets (process-level). CRIU (Checkpoint/Restore In Userspace) is the open-source tool for the second way on Linux. Fix exactness bugs in CRIU, or build and measure an application-level state library, and compare speed, size and fidelity. Two tracks: an open-source track in CRIU and a self-contained track that needs no upstream merge.

**Difficulty: Beginner to intermediate**

**Skills to start:** Python, reading C, the Linux command line, processes, file descriptors and sockets.

**Why it is worth solving.** Agent frameworks now treat pause and resume as a core feature. LangGraph checkpointers save a thread's state for "human-in-the-loop workflows, time travel, and fault tolerance" ([LangGraph](https://docs.langchain.com/oss/python/langgraph/persistence)). The OpenAI Agents SDK serializes a paused run with `RunState.to_json()` and loads it later, possibly in "a different process" ([Agents SDK](https://openai.github.io/openai-agents-python/human_in_the_loop/)). Pydantic AI runs agents on durable-execution engines (Temporal, DBOS, Prefect and Restate) so they survive crashes ([Pydantic AI](https://ai.pydantic.dev/durable_execution/overview/)). The same need shows up at the process level. Kubernetes can checkpoint a running container so that "you could move it to a different computer" (beta since v1.30, on by default; [Kubernetes](https://kubernetes.io/docs/reference/node/kubelet-checkpoint-api/)). [Podman](https://docs.podman.io/en/latest/markdown/podman-container-checkpoint.1.html) and NVIDIA's [cuda-checkpoint](https://github.com/NVIDIA/cuda-checkpoint) build on CRIU, [Firecracker](https://github.com/firecracker-microvm/firecracker/blob/main/docs/snapshotting/snapshot-support.md) resumes microVM snapshots in a different process, and Kubernetes' [agent-sandbox](https://github.com/kubernetes-sigs/agent-sandbox) adds hibernation and automatic resume for agent runtimes. The hard parts are exactness and safety. Restored state must match the original exactly, and a checkpoint holds secrets: Kubernetes warns that it "contains all memory pages", and the Agents SDK says to deserialize snapshots only from trusted storage.

**What students learn (technical)**

- What agent state is made of, and the trade-off between application-level and process-level checkpointing
- Self-describing formats ([JSON](https://www.json.org/), [MessagePack](https://github.com/msgpack/msgpack/blob/master/spec.md)) against schema-based ones ([Protocol Buffers](https://protobuf.dev/)), and type fidelity: large integers, binary data, Unicode, non-string keys
- Schema evolution: adding and removing fields while old readers and new writers keep working ([protobuf rules](https://protobuf.dev/programming-guides/proto3/#updating), [Avro schema resolution](https://avro.apache.org/docs/1.12.0/specification/))
- Crash-consistent checkpoints: atomic writes, fsync and rename, and versioned snapshots
- Process checkpoint/restore: freezing a process tree, dumping memory, file descriptors and sockets, and CRIU's protobuf [image files](https://github.com/checkpoint-restore/criu/tree/criu-dev/images)
- Moving state between machines: CPU feature compatibility, [TCP connection repair](https://criu.org/TCP_connection) and [live migration](https://criu.org/Live_migration)
- Property-based testing of round trips ([Hypothesis](https://github.com/HypothesisWorks/hypothesis)), and measuring latency, CPU, memory, pause time and checkpoint size

**Track A: open source (CRIU)**

- *Work area, not a fixed issue list.* CRIU is growing. Issues and pull requests not written by bots went from 100 (May–Jul 2026) to 174 (Aug–Oct), and issues alone from 18 to 31. 138 open issues had no assignee on 2026-11-21. CRIU accepts GitHub pull requests ([CONTRIBUTING](https://github.com/checkpoint-restore/criu/blob/criu-dev/CONTRIBUTING.md)). Reviews of C patches can take weeks, which is why the project runs 12 weeks. The issues below are examples: pick and announce yours in week 1.
- *Example open, unassigned issues (2026-11-21):* [#3218 expose --inherit-fd through pycriu and the service-mode RPC](https://github.com/checkpoint-restore/criu/issues/3218) · [#3217 restore fails with "bad size" when a Python process keeps its log file open](https://github.com/checkpoint-restore/criu/issues/3217) · [#3120 portability of saved CPU register (xsave) state across CPUs](https://github.com/checkpoint-restore/criu/issues/3120) · [#2457 restoring TCP connections on a different host](https://github.com/checkpoint-restore/criu/issues/2457) · [#2078 option to keep secrets out of checkpoint images](https://github.com/checkpoint-restore/criu/issues/2078)
- *Work:* start with the Python side ([pycriu](https://github.com/checkpoint-restore/criu/tree/criu-dev/lib/pycriu), [crit](https://github.com/checkpoint-restore/criu/tree/criu-dev/crit)) or a reproducible restore bug. Fix two or three issues with [ZDTM](https://github.com/checkpoint-restore/criu/tree/criu-dev/test/zdtm) tests, and measure dump and restore before and after.
- *Deliverables:* merged fixes with tests; before-and-after measurements of pause time and image size.

**Track B: self-contained**

- Build a Python library that serializes a realistic agent state (messages, tool results, binary files, pending approvals) as JSON, MessagePack and Protocol Buffers and sends it between two processes over Unix domain sockets, at 4 KB, 64 KB, 1 MB and 16 MB.
- Prove exact recovery with property-based tests. Add schema evolution (a v1 writer read by a v2 reader, and the reverse) and crash-safe checkpoints to disk: kill the writer mid-write and resume from the last good checkpoint, then resume on a second machine over TCP.
- Checkpoint the same agent process with CRIU and compare its image size and pause time with the application-level formats.
- *Deliverables:* the library with exact-recovery, schema-evolution and crash tests; a report on latency, CPU, memory and size for each format and size, plus the CRIU comparison.

**Timeline**

1. Weeks 1–2: [build CRIU](https://github.com/checkpoint-restore/criu/blob/criu-dev/INSTALL.md), checkpoint and restore a small Python agent loop, and run part of the ZDTM suite; pick and announce issues.
2. Weeks 3–4: reproduce chosen issues (Track A) or define the state model, generate it at four sizes, and implement the three formats with exact-recovery tests (Track B).
3. Weeks 5–8: fix issues with tests (Track A) or add socket transfer, schema evolution, crash-safe checkpoints and cross-machine resume (Track B).
4. Weeks 9–10: measure pause time, size, latency, CPU and memory at each state size.
5. Week 11: edge cases (large integers, binary data, Unicode, open files and sockets).
6. Week 12: write up.

**Industry benchmark.** CRIU's [ZDTM test suite](https://github.com/checkpoint-restore/criu/tree/criu-dev/test/zdtm), which every CRIU change must pass; pause time and pages written from CRIU's own [dump statistics](https://github.com/checkpoint-restore/criu/blob/criu-dev/images/stats.proto) (`freezing_time`, `frozen_time`, `pages_written`); for formats, the metrics of the [Rust serialization benchmark](https://github.com/djkoloski/rust_serialization_benchmark) (serialize time, deserialize time, size, zstd size), plus byte-exact round trips on every generated state.

**Team.** One student owns the state model and correctness tests, one the CRIU fixes or the transfer and checkpoint code, and one measurement. About 12–15 hours a week each.

**Who's hiring**

- *US:* [E2B](https://jobs.ashbyhq.com/e2b/98c4b5ca-05c0-4456-9b86-78fa4922d448), [Temporal](https://jobs.ashbyhq.com/temporal/cfc85072-6669-4671-afd4-e860f7072668)
- *India:* [Everpure](https://job-boards.greenhouse.io/purestorage/jobs/8023892), [Temporal](https://jobs.ashbyhq.com/temporal/db6c81bf-1af3-4792-9473-1a8ee4518a06)
- *Indian startups in this area:* [Mem0](https://www.dealstreetasia.com/stories/mem0-basis-set-ventures-461459), [Emergent](https://inc42.com/buzz/emergent-joins-unicorn-club-after-raising-130-mn-at-1-5-bn-valuation/)
- *Job listings, November 2026:* distributed systems: US 5,617, India up to 29,100 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: AI agents 10.6% → 20.3% and Linux kernel 1.1% → 1.4% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** Medium to high for agent-infrastructure, durable-execution and container-platform roles. Barrier: low for Track B, medium for Track A (Linux internals and C).
