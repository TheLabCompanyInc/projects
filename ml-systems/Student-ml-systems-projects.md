# Open-source PyTorch and vLLM projects: student guide

As of 2026-10-31

Each issue link is labeled **Direct** (part of the project work), **Related** (the same code or tool the project uses) or **Starter** (a first contribution to that codebase).

This guide contains nine open-source project specifications for teams of three students. Each project contributes code to vLLM or PyTorch. Seven projects run for 12 weeks and two run for 6 months, and they are listed in order of duration. Three of them need no GPU at all.

## The problem worth solving

Serving large language models (LLMs) at scale is expensive, and companies are hiring engineers who can make serving engines faster, cheaper and more reliable.

- **What frontier labs ask for.** Anthropic's inference-engine role asks for a clear model of how prefill and decode use compute, memory and interconnect; Rust or C++; profiling before optimizing; experience with caches, allocators or schedulers; and determinism and replay. It also says that model quality matters more than efficiency ([posting](https://jobs.generalcatalyst.com/companies/anthropic/jobs/92761981-performance-engineer-inference-engine), now closed). DeepMind postings ask for open-source contributions, including work on PyTorch and vLLM ([applied AI](https://jobs.anitab.org/companies/google-24698/jobs/83559721-staff-research-engineer-applied-ai-deepmind), [Gemmaverse](https://jobs.anitab.org/companies/google-24698/jobs/79917216-research-engineer-gemmaverse-variants-research-deepmind)).
- **Where the open work is.** vLLM lists its planned work by team in its [Q4 2026 roadmap](https://github.com/vllm-project/vllm/issues/61024). Eight of the nine projects target an item on it; project 7 follows the earlier Q2 2026 roadmap.
- **Why open source.** A merged pull request (PR) is public evidence of skill. The engine's own maintainers review it, and it counts the same wherever the student lives.

## At a glance

| Project | Duration | Difficulty | GPU needed | Language | Headline result |
| --- | --- | --- | --- | --- | --- |
| 1. Batch-invariant, replayable inference | 12 weeks | Intermediate | Any recent NVIDIA GPU | Python | Identical outputs across batch sizes; merged fixes |
| 2. Rust frontend parity | 12 weeks | Intermediate | Only for final numbers | Rust | Merged parity PRs; lower host overhead |
| 3. Rejection-sampling kernel for speculative decoding | 12 weeks | Advanced | Hopper or Blackwell | Helion or Triton | Faster speculative decoding at batch sizes 1–16 |
| 4. Roofline observability per forward pass | 12 weeks | Intermediate | Only for validation | Python | Where time and memory traffic go, per step |
| 5. Faster vLLM CI | 12 weeks | Beginner to intermediate | None | Python | Shorter time to signal; flaky tests quarantined |
| 6. AI-agent CI shepherd | 12 weeks | Beginner to intermediate | None | Python or Rust | Agent triage of CI failures |
| 7. torch.compile graph-break fixes | 12 weeks | Intermediate | None | Python, C++ | Merged PyTorch fixes; fewer graph breaks |
| 8. Production FP4 KV cache | 6 months | Advanced | Blackwell, plus some Hopper time | Python, Triton or CUDA | Accuracy-validated FP4 KV-cache configurations |
| 9. Disk-backed KV offloading with agent-aware eviction | 6 months | Advanced | One recent NVIDIA GPU and an NVMe SSD | Python, Rust or C++ | Higher cache hit rate, lower time to first token |

## Hardware requirements

- **No GPU (projects 5, 6 and 7):** a laptop. vLLM runs on a CPU for development ([CPU install](https://docs.vllm.ai/en/latest/getting_started/installation/cpu.html)), and the front end of torch.compile works the same way on any device.
- **CPU first (projects 2 and 4):** develop on a CPU, then use a few hours of cloud or lab GPU time at the end for final numbers.
- **One recent NVIDIA GPU (projects 1 and 9):** an RTX 4090, or a cloud L4 or H100. Project 9 also needs a fast NVMe SSD.
- **A specific GPU (projects 3 and 8):** project 3 needs a Hopper GPU (H100 or H200) or a Blackwell GPU. Project 8 needs a Blackwell GPU for native 4-bit floating point (FP4), such as an RTX 50-series card or a cloud B200, plus some cloud Hopper time in month 4.
- **Do not use upstream CI for day-to-day testing.** vLLM's GPU continuous integration (CI) runs on a PR only after a maintainer approves it or adds the `ready` label ([contributing guide](https://docs.vllm.ai/en/latest/contributing/)). Use it for final validation only.

## Getting started: the CI on-ramp

The barrier to entry is moderate. It comes mostly from learning a large codebase, not from hardware.

- **Setup is light.** Python-only vLLM changes install without compiling: `VLLM_USE_PRECOMPILED=1 uv pip install -e .` ([guide](https://docs.vllm.ai/en/latest/contributing/)). Building PyTorch from source takes longer.
- **Start with CI, whichever project you choose.** In weeks 1–3, each teammate aims to land one small CI fix: a flaky test, a slow test, or an entry in the [CI failures guide](https://docs.vllm.ai/en/latest/contributing/ci/failures.html). This teaches the codebase and the test matrix, and it earns maintainer trust, so later PRs are reviewed sooner.
- **The real hurdles.** The hard parts are finding a well-scoped issue and waiting for reviews, which can take days or weeks. Comment on the roadmap item and join its special interest group (SIG) channel before writing code. At the time of writing, vLLM had 17 "good first issue" and 26 "help wanted" issues, and PyTorch had 41 "good first issue" issues.

### Project 1 — Batch-invariant, replayable inference

**12 weeks · any recent NVIDIA GPU.** Make vLLM return bitwise-identical outputs for the same request regardless of batch size, prefix caching or speculative decoding, and build the replay tool and property tests that prove it.

**Difficulty:** Intermediate · **Skills to start:** Python, PyTorch, pytest and Hypothesis, reading CUDA or Triton kernels.

**Why it is worth solving.** Thinking Machines sent 1,000 identical requests at temperature 0 and received 80 different outputs, because kernel results change with batch size ([blog](https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/), [arXiv 2506.09501](https://arxiv.org/abs/2506.09501)). vLLM's [batch-invariant mode](https://docs.vllm.ai/en/latest/features/batch_invariance.html) still has open gaps, and reinforcement learning (RL) needs it ([Q4 RL roadmap](https://github.com/vllm-project/vllm/issues/58990)). Anthropic's posting asks for "determinism, replay, property-based tests".

**Hardware and tools**

- An RTX 4090, or a cloud L4 or H100
- [vLLM](https://github.com/vllm-project/vllm), [Hypothesis](https://github.com/HypothesisWorks/hypothesis)

**Timeline**

1. Weeks 1–2: build vLLM and reproduce the nondeterminism on a small model.
2. Weeks 3–4: build a replay tool that varies batch size, prefix-cache state and speculative-decoding settings.
3. Weeks 5–7: write property tests and trace each failure to a kernel or code path.
4. Weeks 8–10: fix two or three open gaps upstream.
5. Weeks 11–12: add the tests to CI and write up the results.

**Team.** One student builds the replay tool, one writes property tests and traces failures, and one makes the upstream fixes. Each student spends about 12–15 hours a week.

**Deliverables.** Merged fixes, a coverage matrix showing which features keep outputs identical, and a replay tool.

**Codebase and possible PRs.** [vLLM](https://github.com/vllm-project/vllm) · **Direct:** [#51902 FA3 breaks batch invariance](https://github.com/vllm-project/vllm/issues/51902) · **Direct:** [#39096 batch invariance with CUDA graphs](https://github.com/vllm-project/vllm/issues/39096) · **Direct:** [#54506 batch invariance for speculative decoding](https://github.com/vllm-project/vllm/issues/54506)

**Job fit.** High technical depth and high job readiness for inference and RL-infrastructure roles. Barrier: medium (Python, plus reading GPU kernels).

### Project 2 — Rust frontend parity

**12 weeks · GPU only for final numbers.** Close the API gaps that keep vLLM's memory-safe Rust frontend from becoming the default, and measure the host-side overhead it removes.

**Difficulty:** Intermediate · **Skills to start:** Rust, async Rust, OpenAI-compatible HTTP APIs, Python.

**Why it is worth solving.** The Q4 roadmap aims to make the Rust frontend the default ([#61024](https://github.com/vllm-project/vllm/issues/61024); for example, [#63887](https://github.com/vllm-project/vllm/issues/63887)). Host overhead is an active research topic ([TaxBreak, arXiv 2603.12465](https://arxiv.org/abs/2603.12465)). Anthropic's posting asks for Rust or C++ and says "accelerators should never be waiting due to other overheads".

**Hardware and tools**

- A laptop, plus a few GPU hours at the end
- Rust, [vLLM](https://github.com/vllm-project/vllm), [vllm bench serve](https://docs.vllm.ai/en/latest/cli/bench/serve.html)

**Timeline**

1. Weeks 1–2: build the Rust frontend and list the open parity issues.
2. Weeks 3–8: fix parity gaps (Responses API, tool calls and reasoning outputs), each with tests.
3. Weeks 9–10: profile host time per request and fix the largest cost.
4. Weeks 11–12: compare time to first token (TTFT) and inter-token latency for the Python and Rust frontends, and write up the results.

**Team.** One student works on parity features, one on tests and CI, and one on profiling and benchmarks. Each student spends about 12–15 hours a week.

**Deliverables.** Merged PRs and a measured reduction in host overhead.

**Codebase and possible PRs.** [vLLM](https://github.com/vllm-project/vllm) · **Direct:** [#44280 Rust frontend parity roadmap](https://github.com/vllm-project/vllm/issues/44280) · **Direct:** [#63917 differences from the Python frontend](https://github.com/vllm-project/vllm/issues/63917) · **Direct:** [#62460 completions rejects an array of prompts](https://github.com/vllm-project/vllm/issues/62460)

**Job fit.** High technical depth. Of the projects that run mostly on a CPU, this one matches Anthropic's posting most closely. Barrier: medium-high (Rust, plus vLLM's request path).

### Project 3 — Rejection-sampling kernel for speculative decoding

**12 weeks · Hopper or Blackwell GPU.** Write a fused rejection-sampling kernel in Helion or Triton and contribute it to vLLM, with a test that the output distribution matches the reference exactly.

**Difficulty:** Advanced · **Skills to start:** Python, PyTorch, Triton or CUDA, Nsight profiling, probability.

**Why it is worth solving.** The Q4 roadmap calls for optimized rejection-sampling kernels for low-latency inference ([#61024](https://github.com/vllm-project/vllm/issues/61024)). The kernel implements the core rule of [speculative decoding (arXiv 2211.17192)](https://arxiv.org/abs/2211.17192), which draft models such as [EAGLE-3](https://arxiv.org/abs/2503.01840) rely on. Inference roles in industry list speculative decoding as a focus area ([GMI Cloud](https://jobright.ai/jobs/info/6a5f6206b0f20036bc630a73)).

**Hardware and tools**

- An H100, H200 or Blackwell GPU, in the cloud or in a lab
- [Helion](https://github.com/pytorch/helion), [Triton](https://github.com/triton-lang/triton), [vLLM](https://github.com/vllm-project/vllm), Nsight

**Timeline**

1. Weeks 1–2: profile speculative decoding at batch sizes 1 and 16.
2. Weeks 3–6: write the fused kernel and the distribution-equivalence test.
3. Weeks 7–9: integrate the kernel into vLLM and make it work with CUDA graphs.
4. Weeks 10–11: benchmark it with EAGLE, multi-token prediction (MTP) and n-gram draft methods.
5. Week 12: respond to review and write up the results.

**Team.** One student writes the kernel, one handles integration and correctness, and one runs benchmarks. Each student spends about 12–15 hours a week.

**Deliverables.** A merged kernel and its measured speedup at batch sizes 1–16.

**Codebase and possible PRs.** [vLLM](https://github.com/vllm-project/vllm) · **Related:** [#63942 rejection sampling not covered by profiling](https://github.com/vllm-project/vllm/issues/63942) · **Related:** [PR #64242 rejection-sampler precision fix](https://github.com/vllm-project/vllm/pull/64242)

**Job fit.** Very high technical depth and job readiness for inference-performance roles. Barrier: high (experience with Triton or CUDA).

### Project 4 — Roofline observability per forward pass

**12 weeks · GPU only for validation.** Extend vLLM's forward-pass metrics so that every step reports the floating-point operations (FLOPs) and memory bandwidth achieved, compared with the GPU's peak. Then use the metrics to find one real bottleneck and propose or land a fix.

**Difficulty:** Intermediate · **Skills to start:** Python, PyTorch, transformer FLOP and byte math, GPU profiling.

**Why it is worth solving.** vLLM recently added per-step forward-pass metrics ([PR #52061](https://github.com/vllm-project/vllm/pull/52061)), and the Q4 roadmap builds on them. The method follows the [roofline survey (arXiv 2402.16363)](https://arxiv.org/abs/2402.16363). Anthropic's posting asks engineers to model "where the time and bytes go, and what sets the bound".

**Hardware and tools**

- A laptop, plus a few GPU hours to validate against Nsight Compute
- [vLLM](https://github.com/vllm-project/vllm), PyTorch profiler, Nsight Compute

**Timeline**

1. Weeks 1–2: build a cost model of FLOPs and bytes for attention, multilayer perceptron (MLP) and mixture-of-experts (MoE) layers.
2. Weeks 3–6: export achieved and peak values for each step, and validate them on sample steps.
3. Weeks 7–9: produce roofline reports for prefill-heavy, decode-heavy and mixed workloads.
4. Weeks 10–11: find one real bottleneck and propose or land a fix.
5. Week 12: contribute the work upstream and write up the results.

**Team.** One student builds the cost model, one handles metrics and validation, and one does the analysis and fix. Each student spends about 12–15 hours a week.

**Deliverables.** Merged metrics PRs, roofline reports, and one bottleneck explained.

**Codebase and possible PRs.** [vLLM](https://github.com/vllm-project/vllm) · **Direct:** [#38760 per-iteration forward-pass metrics RFC](https://github.com/vllm-project/vllm/issues/38760) · **Related:** [#55259 startup self-benchmarking RFC](https://github.com/vllm-project/vllm/issues/55259)

**Job fit.** High technical depth. It trains the same reasoning that inference interviews test. Barrier: medium.

### Project 5 — Faster vLLM CI

**12 weeks · no GPU.** Reduce the time vLLM's CI takes to report a result, using automatic test selection and finer sharding, and quarantine flaky tests.

**Difficulty:** Beginner to intermediate · **Skills to start:** Python, pytest, CI pipelines (Buildkite YAML), Git.

**Why it is worth solving.** The Q4 CI roadmap targets a 30-minute time to signal, automatic test selection and flaky-test management ([#61024](https://github.com/vllm-project/vllm/issues/61024)). The work builds on [predictive test selection at Meta (arXiv 1810.05286)](https://arxiv.org/abs/1810.05286) and [flaky builds in GitHub Actions (arXiv 2602.02307)](https://arxiv.org/abs/2602.02307).

**Hardware and tools**

- A laptop
- vLLM's [Buildkite pipelines](https://github.com/vllm-project/vllm/tree/main/.buildkite), [CI failures guide](https://docs.vllm.ai/en/latest/contributing/ci/failures.html), pytest

**Timeline**

1. Weeks 1–2: map the pipeline and collect run times and failures for each test.
2. Weeks 3–5: select tests from the changed files, and validate the selection on past PRs.
3. Weeks 6–8: add pytest-level sharding and default timeouts.
4. Weeks 9–10: detect flaky tests and keep a quarantine list.
5. Weeks 11–12: contribute the work upstream and write up the results.

**Team.** One student works on test selection, one on sharding, and one on flaky-test analysis. Each student spends about 12–15 hours a week.

**Deliverables.** Merged CI PRs, the minutes saved per run, and a flaky-test report.

**Codebase and possible PRs.** [vLLM CI pipelines](https://github.com/vllm-project/vllm/tree/main/.buildkite) · **Direct:** [#57372 recurring flaky infrastructure failures](https://github.com/vllm-project/vllm/issues/57372) · **Direct:** [open CI-failure issues](https://github.com/vllm-project/vllm/issues?q=is%3Aopen+label%3Aci-failure)

**Job fit.** Medium technical depth. It is strong for infrastructure roles and weaker for inference roles. Barrier: low, and it is the easiest way into the codebase.

### Project 6 — AI-agent CI shepherd

**12 weeks · no GPU.** Build an AI agent that triages failed vLLM CI runs, groups related failures, names the likely cause and flags weak unit tests. The agent is exposed as Model Context Protocol (MCP) tools.

**Difficulty:** Beginner to intermediate · **Skills to start:** Python or Rust, LLM APIs, MCP basics, log parsing.

**Why it is worth solving.** The Q4 roadmap asks for "agent-assisted reviewers and CI shepherds, with checks for unit-test quality" ([#61024](https://github.com/vllm-project/vllm/issues/61024)). The work builds on [SWE-bench (arXiv 2310.06770)](https://arxiv.org/abs/2310.06770) and [LLM-based unit-test improvement at Meta (arXiv 2402.09171)](https://arxiv.org/abs/2402.09171).

**Hardware and tools**

- A laptop and an LLM API key
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) or [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk); Buildkite logs

**Timeline**

1. Weeks 1–2: label a set of past failures as a real bug, a flaky test or an infrastructure problem.
2. Weeks 3–5: build MCP tools for logs, diffs and failure history.
3. Weeks 6–8: build the triage agent and score it on the labeled set.
4. Weeks 9–10: add a test-quality check that asks whether a test fails when its change is reverted.
5. Weeks 11–12: run a live pilot with maintainers and write up the results.

**Team.** One student owns the data and labels, one the MCP tools, and one the agent and its evaluation. Each student spends about 12–15 hours a week.

**Deliverables.** An open-source MCP server, its triage accuracy, and maintainer feedback.

**Codebase and possible PRs.** [vLLM](https://github.com/vllm-project/vllm) · **Direct:** [open CI-failure issues to label and triage](https://github.com/vllm-project/vllm/issues?q=is%3Aopen+label%3Aci-failure) · **Direct:** [#57372 recurring flaky infrastructure failures](https://github.com/vllm-project/vllm/issues/57372)

**Job fit.** Medium technical depth. It is strong for AI-tooling roles if the evaluation is rigorous. Barrier: low to medium.

### Project 7 — torch.compile graph-break fixes

**12 weeks · no GPU.** Fix graph breaks and front-end bugs in PyTorch's torch.compile, so that more model code compiles as a single graph.

**Difficulty:** Intermediate · **Skills to start:** Python, PyTorch internals, C++ basics, building from source.

**Why it is worth solving.** A graph break splits a model into pieces that the compiler cannot optimize together ([torch.compile docs](https://docs.pytorch.org/docs/stable/torch.compiler.html)). vLLM depends on torch.compile and develops it jointly with PyTorch ([Q2 2026 roadmap](https://github.com/vllm-project/vllm/issues/39749)). The design is described in the [PyTorch 2 paper (ASPLOS 2024)](https://pytorch.org/blog/pytorch-2-paper-tutorial/).

**Hardware and tools**

- A laptop
- [PyTorch](https://github.com/pytorch/pytorch) built from source; [contribution guide](https://github.com/pytorch/pytorch/blob/main/CONTRIBUTING.md)

**Timeline**

1. Weeks 1–2: build PyTorch and land a fix for a "good first issue".
2. Weeks 3–4: classify graph breaks in real models, including vLLM's.
3. Weeks 5–10: fix the most common causes upstream, each with a test.
4. Weeks 11–12: count graph breaks before and after, and write up the results.

**Team.** Each student owns one class of graph break, and all three share triage. Each student spends about 12–15 hours a week.

**Deliverables.** Merged PyTorch PRs and graph-break counts before and after.

**Codebase and possible PRs.** [PyTorch](https://github.com/pytorch/pytorch) · **Direct:** [#202371 AttributeError escapes try/except after a graph break](https://github.com/pytorch/pytorch/issues/202371) · **Direct:** [#201744 missing return graph-breaks on `__hash__`](https://github.com/pytorch/pytorch/issues/201744) · **Direct:** [#196198 fullgraph does not enforce a graph break](https://github.com/pytorch/pytorch/issues/196198)

**Job fit.** High technical depth. It is strong for ML-compiler and framework roles, but it shows no GPU or serving work. Barrier: medium.

### Project 8 — Production FP4 KV cache

**6 months · Blackwell GPU.** Make the FP4 key-value (KV) cache ready for production: accuracy evaluations, recommended configurations, rotations or per-head scaling to recover accuracy, and kernel support on at least one more GPU generation.

**Difficulty:** Advanced · **Skills to start:** Python, PyTorch, CUDA or Triton, quantization, LLM evaluation.

**Why it is worth solving.** KV-cache memory limits how many requests and how much context a GPU can serve. The Q4 roadmap calls for production FP4 KV caches with published accuracy evaluations ([#61024](https://github.com/vllm-project/vllm/issues/61024), [PR #46963](https://github.com/vllm-project/vllm/pull/46963)). The work builds on [KIVI](https://arxiv.org/abs/2402.02750), [KVQuant](https://arxiv.org/abs/2401.18079) and [QuaRot](https://arxiv.org/abs/2404.00456).

**Hardware and tools**

- An RTX 50-series card or a cloud B200, plus cloud Hopper (H100) time in month 4
- [vLLM](https://github.com/vllm-project/vllm), [torchao](https://github.com/pytorch/ao), [RULER](https://github.com/NVIDIA/RULER), [lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness)

**Timeline**

1. Month 1: reproduce the 8-bit (FP8) and FP4 KV-cache results and build the evaluation suite.
2. Month 2: measure accuracy across context lengths and find the sensitive layers and heads.
3. Month 3: apply rotations or per-head scaling to recover accuracy.
4. Month 4: extend kernel support to Hopper GPUs.
5. Month 5: measure throughput and memory at production concurrency.
6. Month 6: contribute the work upstream and draft a workshop paper.

**Team.** One student owns evaluation, one kernels, and one accuracy recovery. Each student spends about 15–20 hours a week.

**Deliverables.** Merged configurations and kernels, and a public accuracy report.

**Codebase and possible PRs.** [vLLM](https://github.com/vllm-project/vllm) · **Direct:** [#61225 NVFP4 KV cache corrupt under one layout](https://github.com/vllm-project/vllm/issues/61225) · **Direct:** [#47684 NVFP4 KV serving on pre-Blackwell GPUs](https://github.com/vllm-project/vllm/issues/47684) · **Direct:** [#63605 NVFP4 KV cache with attention sinks](https://github.com/vllm-project/vllm/issues/63605)

**Job fit.** Very high technical depth and job readiness; the results could form a workshop paper. Barrier: high.

### Project 9 — Disk-backed KV offloading with agent-aware eviction

**6 months · one recent NVIDIA GPU and an NVMe SSD.** Add a disk tier to vLLM's KV cache, with eviction and prefetching guided by agent hints such as session time-to-live (TTL) values, and evaluate it on multi-turn agent traces.

**Difficulty:** Advanced · **Skills to start:** Python, Rust or C++, async I/O, caching and eviction, PyTorch.

**Why it is worth solving.** Agent workloads resend long shared prefixes on every turn. The Q4 roadmap adds disk-backed offloading and agent hints for cache TTLs and prefetching ([#61024](https://github.com/vllm-project/vllm/issues/61024)). The work builds on [PagedAttention](https://arxiv.org/abs/2309.06180), [CachedAttention](https://arxiv.org/abs/2403.19708) and [Mooncake](https://arxiv.org/abs/2407.00079). Anthropic's posting says: "Keep model state cached and reuse it whenever that is cheaper than computing it again."

**Hardware and tools**

- One recent NVIDIA GPU (an RTX 4090, or a cloud L4 or H100) and a fast NVMe SSD
- vLLM KV connectors, [LMCache](https://github.com/LMCache/LMCache), [NIXL](https://github.com/ai-dynamo/nixl); Rust or C++ for the I/O path

**Timeline**

1. Month 1: map the offloading path and collect multi-turn agent traces.
2. Month 2: build the disk tier with asynchronous I/O and add crash-safety tests.
3. Month 3: add eviction and prefetch policies (least recently used, TTL hints and predicted next turn).
4. Month 4: overlap disk reads with computation.
5. Month 5: compare hit rate, TTFT and throughput with GPU-only caching and CPU offloading.
6. Month 6: contribute the work upstream and draft a workshop paper.

**Team.** One student builds the storage tier, one the policies, and one the benchmarks and traces. Each student spends about 15–20 hours a week.

**Deliverables.** A merged disk tier and policy, with hit rate and TTFT measured on agent traces.

**Codebase and possible PRs.** [vLLM](https://github.com/vllm-project/vllm) · **Direct:** [#52113 session-aware KV cache hints RFC](https://github.com/vllm-project/vllm/issues/52113) · **Direct:** [#63359 agent hints to reuse prompt tokens](https://github.com/vllm-project/vllm/issues/63359) · **Direct:** [#63602 KV offload tier does not fail fast](https://github.com/vllm-project/vllm/issues/63602)

**Job fit.** Very high technical depth. It matches the allocator, cache and data-transfer skills in Anthropic's posting. Barrier: high.

## Demand in India

- **Bengaluru:** there is clear demand. Sarvam AI's inference role asks for vLLM and CUDA ([posting](https://careers.kula.ai/sarvam-ai/2956/apply)). Coverage of its hiring lists vLLM or SGLang and KV-cache routing as standout skills ([CareerIndia](https://www.careerindia.com/news/sarvam-ai-hiring-surge-3-billion-valuation-tech-roles-2026-011-67087.html)).
- **Kerala:** no vLLM or SGLang postings were found. The state has announced an AI hub costing Rs 350 crore (about US$40 million) ([DT Next](https://www.dtnext.in/news/national/ai-emerging-tech-hub-will-be-set-up-at-rs-350-crore-says-cm-827525)). For Kerala students, these projects lead to remote, Bengaluru and international roles.

## For students

- **Without a GPU:** choose project 5, 6 or 7, or start project 2 or 4 on a CPU.
- **For DeepMind:** DeepMind works mostly in JAX on TPUs, so add a JAX component to show that the skills transfer.
- **A strong finish:** merged PRs under your names, benchmark numbers with the exact command to reproduce them, and a short write-up of what did not work.

## Sources

Every link below was opened and checked on 2026-10-31, and each arXiv ID was matched to its paper title. Issues and pull requests are linked in each project's codebase section.

**Roadmaps**

- [vLLM Q4 2026 roadmap](https://github.com/vllm-project/vllm/issues/61024) · [vLLM Q4 RL roadmap](https://github.com/vllm-project/vllm/issues/58990) · [vLLM Q2 2026 roadmap](https://github.com/vllm-project/vllm/issues/39749) · [Rust frontend engine client, #63887](https://github.com/vllm-project/vllm/issues/63887) · [forward-pass metrics, PR #52061](https://github.com/vllm-project/vllm/pull/52061) · [FP4 KV cache, PR #46963](https://github.com/vllm-project/vllm/pull/46963)

**Postings and demand**

- [Anthropic performance engineer, inference engine](https://jobs.generalcatalyst.com/companies/anthropic/jobs/92761981-performance-engineer-inference-engine) · [DeepMind applied AI](https://jobs.anitab.org/companies/google-24698/jobs/83559721-staff-research-engineer-applied-ai-deepmind) · [DeepMind Gemmaverse](https://jobs.anitab.org/companies/google-24698/jobs/79917216-research-engineer-gemmaverse-variants-research-deepmind) · [GMI Cloud](https://jobright.ai/jobs/info/6a5f6206b0f20036bc630a73)
- India: [Sarvam AI inference role](https://careers.kula.ai/sarvam-ai/2956/apply) · [CareerIndia on Sarvam hiring](https://www.careerindia.com/news/sarvam-ai-hiring-surge-3-billion-valuation-tech-roles-2026-011-67087.html) · [DT Next on Kerala's AI hub](https://www.dtnext.in/news/national/ai-emerging-tech-hub-will-be-set-up-at-rs-350-crore-says-cm-827525)

**Research**

- [Thinking Machines on nondeterminism](https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/) · [arXiv 2506.09501](https://arxiv.org/abs/2506.09501) · [TaxBreak, arXiv 2603.12465](https://arxiv.org/abs/2603.12465)
- [Speculative decoding, arXiv 2211.17192](https://arxiv.org/abs/2211.17192) · [EAGLE-3, arXiv 2503.01840](https://arxiv.org/abs/2503.01840) · [Roofline survey, arXiv 2402.16363](https://arxiv.org/abs/2402.16363)
- [Predictive test selection at Meta, arXiv 1810.05286](https://arxiv.org/abs/1810.05286) · [Flaky builds in GitHub Actions, arXiv 2602.02307](https://arxiv.org/abs/2602.02307) · [SWE-bench, arXiv 2310.06770](https://arxiv.org/abs/2310.06770) · [LLM unit-test improvement at Meta, arXiv 2402.09171](https://arxiv.org/abs/2402.09171)
- [PyTorch 2 paper, ASPLOS 2024](https://pytorch.org/blog/pytorch-2-paper-tutorial/) · [KIVI, arXiv 2402.02750](https://arxiv.org/abs/2402.02750) · [KVQuant, arXiv 2401.18079](https://arxiv.org/abs/2401.18079) · [QuaRot, arXiv 2404.00456](https://arxiv.org/abs/2404.00456)
- [PagedAttention, arXiv 2309.06180](https://arxiv.org/abs/2309.06180) · [CachedAttention, arXiv 2403.19708](https://arxiv.org/abs/2403.19708) · [Mooncake, arXiv 2407.00079](https://arxiv.org/abs/2407.00079)

**Tools and documentation**

- [vLLM](https://github.com/vllm-project/vllm) · [contributing guide](https://docs.vllm.ai/en/latest/contributing/) · [CPU install](https://docs.vllm.ai/en/latest/getting_started/installation/cpu.html) · [CI failures guide](https://docs.vllm.ai/en/latest/contributing/ci/failures.html) · [Buildkite pipelines](https://github.com/vllm-project/vllm/tree/main/.buildkite) · [batch-invariant mode](https://docs.vllm.ai/en/latest/features/batch_invariance.html) · [vllm bench serve](https://docs.vllm.ai/en/latest/cli/bench/serve.html)
- [PyTorch](https://github.com/pytorch/pytorch) · [PyTorch contribution guide](https://github.com/pytorch/pytorch/blob/main/CONTRIBUTING.md) · [torch.compile docs](https://docs.pytorch.org/docs/stable/torch.compiler.html) · [torchao](https://github.com/pytorch/ao) · [Helion](https://github.com/pytorch/helion) · [Triton](https://github.com/triton-lang/triton)
- [Hypothesis](https://github.com/HypothesisWorks/hypothesis) · [RULER](https://github.com/NVIDIA/RULER) · [lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness) · [LMCache](https://github.com/LMCache/LMCache) · [NIXL](https://github.com/ai-dynamo/nixl) · [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) · [MCP Rust SDK](https://github.com/modelcontextprotocol/rust-sdk)
