# Rust and Python frontends: differential testing and host overhead

**Taken by:** Mar Baselios College of Engineering and Technology (MBCET), December 2026.

**12 weeks · laptop, plus a few GPU hours at the end.** vLLM is replacing its Python API server with a Rust one. Find every place the two behave differently, fix the gaps, and measure how much CPU-side overhead each adds to a request. Two tracks: an open-source track in vLLM and a self-contained track that needs no upstream merge.

**Difficulty: Intermediate**

**Skills to start:** Rust, async programming, web API basics (requests, JSON, streaming responses), Python.

**Why it is worth solving.** vLLM plans to make the Rust frontend the default for `vllm serve` "in the near future" ([#68784](https://github.com/vllm-project/vllm/issues/68784), opened 2026-11-19). Every behaviour difference then becomes a user-facing bug. The Rust frontend exists to cut host overhead, which research shows is a real share of inference latency ([TaxBreak, arXiv 2603.12465](https://arxiv.org/abs/2603.12465)).

**What students learn (technical)**

- The request lifecycle in an LLM server: HTTP, server-sent-event streaming, cancellation and backpressure
- Tokenization, detokenization and chat templates
- Parsing tool calls and reasoning output from model text
- How the API server hands requests to the engine across processes
- Finding CPU-side bottlenecks in an async runtime with profilers, and measuring tail latency (time to first token, inter-token latency)
- Differential testing: checking two implementations of one API against each other

**Track A: open source (vLLM)**

- *Work area, not a fixed issue list.* Rust-frontend work is growing: 22 issues and 151 pull requests mentioned it in August 2026 alone. Parity items will close, and new differences will appear once it is the default. Pick issues in week 1.
- *Example open items (2026-11-21):* from [#68784](https://github.com/vllm-project/vllm/issues/68784), items with no pull request yet: `kv_offload` metrics; Mistral tool calls before v11, which are dropped silently; `suffix` on completions; the `admission_rejections` metric. Also [#69067 multimodal CI for the Rust frontend](https://github.com/vllm-project/vllm/issues/69067) and [#63917 differences found side by side](https://github.com/vllm-project/vllm/issues/63917).
- *Timeline:*
  1. Weeks 1–2: run both frontends on a small model; read [#68784](https://github.com/vllm-project/vllm/issues/68784) and the [roadmap](https://github.com/vllm-project/vllm/issues/44280); pick issues.
  2. Weeks 3–5: build the differential harness: chat, completions, tools, reasoning, streaming and multimodal requests, compared field by field.
  3. Weeks 6–9: fix the gaps it finds, each with a test; add multimodal CI coverage.
  4. Weeks 10–11: break host overhead into its parts with the TaxBreak method; benchmark both frontends.
  5. Week 12: write up.
- *Deliverables:* the harness and its divergence report (the core result); merged fixes; a host-overhead breakdown for both frontends.

**Track B: self-contained**

- Build a minimal OpenAI-compatible LLM server in Rust in front of [llama.cpp](https://github.com/ggml-org/llama.cpp): streaming, cancellation, tool-call parsing and request queueing.
- Run the same differential harness against it, and benchmark its host overhead against both vLLM frontends.
- *Deliverables:* the server with tests; an overhead comparison across the three servers.

**Industry benchmark.** [`vllm bench serve`](https://docs.vllm.ai/en/latest/cli/bench/serve.html) time to first token and inter-token latency on the same model and GPU for each server; TaxBreak's overhead decomposition.

**Team.** One student owns the harness, one fixes gaps or builds the server, and one profiles and benchmarks. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Anthropic](https://jobs.generalcatalyst.com/companies/anthropic/jobs/92761981-performance-engineer-inference-engine), [NVIDIA](https://jobs.anitab.org/companies/nvidia/jobs/96834490-deep-learning-software-engineer-tensorrt-performance-new-college-grad-2027)
- *India:* [Sarvam AI](https://www.sarvam.ai/careers), [Simplismart](https://wellfound.com/jobs/3650842-machine-learning-engineer), [Composio](https://jobs.ashbyhq.com/composio)
- *Indian startups in this area:* [Portkey](https://yourstory.com/2026/02/ai-application-infra-startup-portkey-raises-series-a-round-elevation-capital), [TrueFoundry](https://wellfound.com/company/truefoundry)
- *Job listings, November 2026:* vLLM: US 292, India 252; Rust: US 1,827, India 121; distributed systems: US 5,617, India up to 29,100 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: Rust 7.5% → 8.5% and LLM inference 1.5% → 2.6% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for inference-serving and API-platform roles. Barrier: medium-high (Rust, plus vLLM's request path).
