# Agent-aware KV-cache tiering: eviction and prefetch

**6 months · one gaming GPU (16 GB or more) and a fast NVMe SSD.** AI agents send the same long conversation history back on every turn, and an LLM server can skip recomputing it if the attention keys and values (the KV cache) from the last turn are still stored. GPU memory is small, so the cache spills to CPU memory and then to disk. Decide what to keep, what to evict and what to fetch back early, using hints about how agents behave. Two tracks: an open-source track in vLLM and a self-contained track that needs no upstream merge.

**Difficulty: Advanced**

**Skills to start:** Python, PyTorch, operating-systems basics (memory, files, threads), caching concepts.

**Why it is worth solving.** vLLM's Q4 2026 roadmap asks to "add disk-backed KV offloading", to "improve multi-tier KV offloading across GPU, host memory, SSD, and distributed storage", and to extend agent hints to "cache-tier TTLs, filesystem eviction, and request-level control of prefetching, eviction, and selective offloading" ([#61024](https://github.com/vllm-project/vllm/issues/61024)). Reusing a stored prefix is much cheaper than recomputing it for multi-turn conversations ([CachedAttention, arXiv 2403.19708](https://arxiv.org/abs/2403.19708)), and production systems build their architecture around the KV cache ([Mooncake, arXiv 2407.00079](https://arxiv.org/abs/2407.00079)). Anthropic's inference posting says: "Keep model state cached and reuse it whenever that is cheaper than computing it again."

**What students learn (technical)**

- The KV-cache memory hierarchy: GPU memory, pinned CPU memory, SSD, and what each move costs
- Paged KV blocks and prefix hashing, which let different requests share a cached prefix ([PagedAttention, arXiv 2309.06180](https://arxiv.org/abs/2309.06180))
- Cache replacement policies: LRU, ARC, time-to-live (TTL) hints, and predicting the next turn
- Overlapping data transfer with computation: asynchronous copies, CUDA streams, prefetching, backpressure
- Failure handling in a storage tier: failed loads, partial writes and crash safety
- Trace-driven simulation, and checking a simulator against real measurements

**Track A: open source (vLLM)**

- *Work area, not a fixed issue list.* KV offloading is one of vLLM's fastest-growing areas: items mentioning "KV offload" went from 332 (May–Jul 2026) to 1,163 (Aug–Oct). vLLM already has CPU and filesystem tiers with LRU and ARC policies ([`vllm/v1/kv_offload`](https://github.com/vllm-project/vllm/tree/main/vllm/v1/kv_offload)), so the work is policies, agent hints and robustness. Pick issues in week 1.
- *Example open items (2026-11-21):* the roadmap items above; [#52113 session-aware KV cache hints](https://github.com/vllm-project/vllm/issues/52113) · [#63359 agent hints to reuse prompt tokens](https://github.com/vllm-project/vllm/issues/63359) · [#63602 an offload tier that does not fail fast](https://github.com/vllm-project/vllm/issues/63602) · [#69024 wrong state after loading from the CPU tier in hybrid models](https://github.com/vllm-project/vllm/issues/69024) · [#69058 a storage connector reports a failed load as finished](https://github.com/vllm-project/vllm/issues/69058)
- *Work:* add an agent-aware eviction or prefetch policy to the existing tiers; fix robustness bugs; measure on agent traces.
- *Deliverables:* merged policy and fixes; hit rate and time to first token on agent traces.

**Track B: self-contained**

- Build a trace-driven simulator of a GPU, CPU and SSD KV-cache hierarchy, with transfer costs measured on your own GPU and SSD.
- Replay Mooncake's public tool-agent and conversation traces ([traces](https://github.com/kvcache-ai/Mooncake/tree/main/FAST25-release/traces)) and compare LRU, ARC, TTL hints and next-turn prediction.
- Check the simulator against real vLLM runs on a subset of the trace.
- *Deliverables:* the simulator with tests; a policy comparison report.

**Timeline**

1. Month 1: map vLLM's offload path; set up the traces; measure transfer costs.
2. Month 2: build the simulator (Track B) or a policy prototype in vLLM (Track A).
3. Month 3: eviction and prefetch policies using agent hints.
4. Month 4: overlap transfers with computation; failure and crash tests.
5. Month 5: compare hit rate, time to first token and throughput against GPU-only caching and plain CPU offloading.
6. Month 6: contribute upstream (Track A) or finish the policy study (Track B); write up as a paper draft.

**Industry benchmark.** Cache hit rate, time to first token and throughput on Mooncake's tool-agent and conversation traces, against GPU-only caching and CPU offloading; comparison with the savings reported by CachedAttention and Mooncake.

**Team.** One student owns the storage tiers, one the policies, and one the traces and benchmarks. About 15–20 hours a week each.

**Who's hiring**

- *US:* [Anthropic](https://jobs.generalcatalyst.com/companies/anthropic/jobs/92761981-performance-engineer-inference-engine), [NVIDIA](https://jobs.anitab.org/companies/nvidia/jobs/96834490-deep-learning-software-engineer-tensorrt-performance-new-college-grad-2027)
- *India:* [Sarvam AI](https://www.sarvam.ai/careers), [Simplismart](https://wellfound.com/jobs/3650842-machine-learning-engineer)
- *Indian startups in this area:* [Neysa](https://entrackr.com/news/gen-ai-startup-neysa-turns-unicorn-after-blackstone-led-12-bn-funding-11109995), [Yotta](https://inc42.com/features/how-yotta-is-building-its-ai-infra-playbook-to-serve-global-enterprises/), [Composio](https://composio.dev/blog/series-a)
- *Job listings, November 2026:* vLLM: US 292, India 252; GPU cluster: US 70, India up to 3,172; C++: India 11,621 (no reliable US count); distributed systems: US 5,617, India up to 29,100 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: LLM inference 1.5% → 2.6% and AI agents 10.6% → 20.3% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Paper potential: Yes (workshop).** Agent-aware eviction and prefetch, evaluated on public agent traces and checked against a real serving engine, is a new result in a fast-moving area.

**Job fit.** Very high for inference, caching and storage roles. Barrier: high.
