# Open-source PyTorch and vLLM projects

As of 2026-10-31

Each issue link is labeled **Direct** (part of the project work), **Related** (the same code or tool the project uses) or **Starter** (a first contribution to that codebase).

### 1. Batch-invariant, replayable inference

- This project makes vLLM return bitwise-identical outputs for the same request, regardless of batch size, prefix caching or speculative decoding.
- It builds a replay tool and property-based tests (Hypothesis) that find where outputs differ, and then fixes those gaps upstream.
- **Difficulty:** Intermediate; **skills to start:** Python, PyTorch, pytest and Hypothesis, reading CUDA or Triton kernels
- **GPU needed:**
  - Yes, one recent NVIDIA GPU, because the differences come from GPU kernels
- **Result:**
  - Merged fixes and a coverage matrix showing which features and models keep outputs identical
- **Industry benchmark:**
  - 1,000 completions of one prompt at temperature 0 should produce one unique output
  - Thinking Machines measured 80 unique outputs before batch invariance ([blog](https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/))
- **Codebase and possible PRs:**
  - [vLLM](https://github.com/vllm-project/vllm)
  - **Direct:** [#51902 FA3 breaks batch invariance](https://github.com/vllm-project/vllm/issues/51902)
  - **Direct:** [#39096 batch invariance with CUDA graphs](https://github.com/vllm-project/vllm/issues/39096)
  - **Direct:** [#54506 batch invariance for speculative decoding](https://github.com/vllm-project/vllm/issues/54506)

### 2. Rust frontend parity

- This project closes the API gaps that prevent vLLM's memory-safe Rust frontend from becoming the default ([Q4 roadmap](https://github.com/vllm-project/vllm/issues/61024)).
- It profiles and removes host-side overhead, so that the GPU does not wait on the server.
- **Difficulty:** Intermediate; **skills to start:** Rust, async Rust, OpenAI-compatible HTTP APIs, Python
- **GPU needed:**
  - Only for the final latency measurements
  - Development runs on a CPU
- **Result:**
  - Merged parity pull requests, and measured time to first token and inter-token latency for the Python and Rust frontends
- **Industry benchmark:**
  - [vllm bench serve](https://docs.vllm.ai/en/latest/cli/bench/serve.html) at several concurrency levels
- **Codebase and possible PRs:**
  - [vLLM](https://github.com/vllm-project/vllm)
  - **Direct:** [#44280 Rust frontend parity roadmap](https://github.com/vllm-project/vllm/issues/44280)
  - **Direct:** [#63917 differences from the Python frontend](https://github.com/vllm-project/vllm/issues/63917)
  - **Direct:** [#62460 completions rejects an array of prompts](https://github.com/vllm-project/vllm/issues/62460)

### 3. Rejection-sampling kernel for speculative decoding

- This project writes a fused rejection-sampling kernel for speculative decoding in [Helion](https://github.com/pytorch/helion) or Triton and contributes it to vLLM, as the Q4 speculative-decoding roadmap requests.
- It includes a test that the output token distribution matches the reference exactly.
- **Difficulty:** Advanced; **skills to start:** Python, PyTorch, Triton or CUDA, Nsight profiling, probability
- **GPU needed:**
  - Yes, a Hopper GPU (H100 or H200) or a Blackwell GPU
- **Result:**
  - More tokens per second at batch sizes 1–16 with EAGLE, multi-token prediction (MTP) and n-gram draft methods
- **Industry benchmark:**
  - vLLM's speculative-decoding benchmarks, compared with the current default kernel
- **Codebase and possible PRs:**
  - [vLLM](https://github.com/vllm-project/vllm)
  - **Related:** [#63942 rejection sampling not covered by profiling](https://github.com/vllm-project/vllm/issues/63942)
  - **Related:** [PR #64242 rejection-sampler precision fix](https://github.com/vllm-project/vllm/pull/64242)

### 4. Roofline observability per forward pass

- This project extends vLLM's new forward-pass metrics ([PR #52061](https://github.com/vllm-project/vllm/pull/52061)) so that every step reports the floating-point operations (FLOPs) and memory bandwidth achieved, compared with the GPU's peak.
- The metrics show prefill and decode bottlenecks without a manual profile, and they are used to find one real bottleneck and propose or land a fix.
- **Difficulty:** Intermediate; **skills to start:** Python, PyTorch, transformer FLOP and byte math, GPU profiling
- **GPU needed:**
  - Only to validate the cost model
  - Development runs on a CPU
- **Result:**
  - Merged observability pull requests and roofline reports for each workload, validated against Nsight Compute
- **Industry benchmark:**
  - Prefill-heavy, decode-heavy and mixed [vllm bench serve](https://docs.vllm.ai/en/latest/cli/bench/serve.html) workloads
- **Codebase and possible PRs:**
  - [vLLM](https://github.com/vllm-project/vllm)
  - **Direct:** [#38760 per-iteration forward-pass metrics RFC](https://github.com/vllm-project/vllm/issues/38760)
  - **Related:** [#55259 startup self-benchmarking RFC](https://github.com/vllm-project/vllm/issues/55259)

### 5. Faster vLLM CI

- This project reduces the time vLLM's continuous integration (CI) takes to report a result, using automatic test selection, finer test sharding and default timeouts.
- It also finds and quarantines flaky tests. These are Q4 CI roadmap items.
- **Difficulty:** Beginner to intermediate; **skills to start:** Python, pytest, CI pipelines (Buildkite YAML), Git
- **GPU needed:**
  - No
  - The work uses CI logs and test metadata
- **Result:**
  - Merged CI pull requests, a measured reduction in time to signal, and a flaky-test report
- **Industry benchmark:**
  - vLLM's roadmap target of a 30-minute time to signal, with [predictive test selection at Meta](https://arxiv.org/abs/1810.05286) as the reference method
- **Codebase and possible PRs:**
  - [vLLM CI pipelines](https://github.com/vllm-project/vllm/tree/main/.buildkite)
  - **Direct:** [#57372 recurring flaky infrastructure failures](https://github.com/vllm-project/vllm/issues/57372)
  - **Direct:** [open CI-failure issues](https://github.com/vllm-project/vllm/issues?q=is%3Aopen+label%3Aci-failure)

### 6. AI-agent CI shepherd

- This project builds an AI agent that triages failed vLLM CI runs, groups related failures, names the likely cause and flags weak unit tests.
- The agent's tools are exposed through the [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol/python-sdk), as the Q4 CI roadmap requests.
- **Difficulty:** Beginner to intermediate; **skills to start:** Python or Rust, LLM APIs, MCP basics, log parsing
- **GPU needed:**
  - No
  - A laptop and an LLM API key are enough
- **Result:**
  - Triage accuracy on a labeled set of past failures, and maintainer feedback from a live pilot
- **Industry benchmark:**
  - A labeled set of past vLLM CI failures (real bug, flaky test or infrastructure problem), scored for the correct cause
- **Codebase and possible PRs:**
  - [vLLM](https://github.com/vllm-project/vllm)
  - **Direct:** [open CI-failure issues to label and triage](https://github.com/vllm-project/vllm/issues?q=is%3Aopen+label%3Aci-failure)
  - **Direct:** [#57372 recurring flaky infrastructure failures](https://github.com/vllm-project/vllm/issues/57372)

### 7. torch.compile graph-break fixes

- This project fixes graph breaks and front-end bugs in PyTorch's torch.compile, so that more model code compiles as a single graph.
- **Difficulty:** Intermediate; **skills to start:** Python, PyTorch internals, C++ basics, building from source
- **GPU needed:**
  - No
  - The front end of torch.compile traces code the same way on any device, and its CPU backend covers code generation
- **Result:**
  - Merged PyTorch pull requests and graph-break counts before and after on a set of models
- **Industry benchmark:**
  - Graph-break counts on real model code, including vLLM models, before and after the fixes
- **Codebase and possible PRs:**
  - [PyTorch](https://github.com/pytorch/pytorch)
  - **Direct:** [#202371 AttributeError escapes try/except after a graph break](https://github.com/pytorch/pytorch/issues/202371)
  - **Direct:** [#201744 missing return graph-breaks on `__hash__`](https://github.com/pytorch/pytorch/issues/201744)
  - **Direct:** [#196198 fullgraph does not enforce a graph break](https://github.com/pytorch/pytorch/issues/196198)

### 8. Production FP4 KV cache

- This project makes the 4-bit floating-point (FP4) key-value (KV) cache ready for production: accuracy evaluations, recommended configurations, rotations or per-head scaling to recover accuracy, and kernel support on Hopper GPUs.
- An FP4 KV cache uses roughly half the memory of an 8-bit (FP8) cache, so a GPU can serve more requests or longer contexts.
- **Difficulty:** Advanced; **skills to start:** Python, PyTorch, CUDA or Triton, quantization, LLM evaluation
- **GPU needed:**
  - Yes, a Blackwell GPU for native FP4 (an RTX 50-series card or a cloud B200), plus some cloud Hopper time
- **Result:**
  - Merged configurations and kernels, a public accuracy report, and memory and throughput gains at production concurrency
- **Industry benchmark:**
  - [RULER](https://github.com/NVIDIA/RULER) long-context accuracy and [lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness), comparing FP4, FP8 and BF16
- **Codebase and possible PRs:**
  - [vLLM](https://github.com/vllm-project/vllm)
  - **Direct:** [#61225 NVFP4 KV cache corrupt under one layout](https://github.com/vllm-project/vllm/issues/61225)
  - **Direct:** [#47684 NVFP4 KV serving on pre-Blackwell GPUs](https://github.com/vllm-project/vllm/issues/47684)
  - **Direct:** [#63605 NVFP4 KV cache with attention sinks](https://github.com/vllm-project/vllm/issues/63605)

### 9. Disk-backed KV offloading with agent-aware eviction

- This project adds a disk tier to vLLM's KV-cache offloading, with eviction and prefetching guided by agent hints such as session time-to-live values. These are Q4 roadmap items.
- It overlaps disk reads with computation so that the GPU does not stall, and the I/O path is written in Rust or C++.
- **Difficulty:** Advanced; **skills to start:** Python, Rust or C++, async I/O, caching and eviction, PyTorch
- **GPU needed:**
  - Yes, one recent NVIDIA GPU (an RTX 4090, or a cloud L4 or H100), plus a fast NVMe SSD
- **Result:**
  - A higher prefix-cache hit rate and a lower time to first token on multi-turn agent traces, compared with GPU-only caching and CPU offloading
- **Industry benchmark:**
  - A comparison with [LMCache](https://github.com/LMCache/LMCache) and vLLM's built-in CPU offloading on the same traces
- **Codebase and possible PRs:**
  - [vLLM](https://github.com/vllm-project/vllm)
  - **Direct:** [#52113 session-aware KV cache hints RFC](https://github.com/vllm-project/vllm/issues/52113)
  - **Direct:** [#63359 agent hints to reuse prompt tokens](https://github.com/vllm-project/vllm/issues/63359)
  - **Direct:** [#63602 KV offload tier does not fail fast](https://github.com/vllm-project/vllm/issues/63602)
