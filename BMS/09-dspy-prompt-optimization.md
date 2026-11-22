# Optimizing LLM programs: prompt and few-shot optimizers with DSPy

**12 weeks · laptop plus LLM API credits.** Many AI products are programs that chain several language-model calls: retrieve passages, rewrite a query, retrieve again, then answer. Each call has a prompt and maybe some worked examples, and hand-tuning them all is slow and breaks when the model changes. Prompt optimizers search over instructions and few-shot examples automatically, scoring each candidate on a small labelled set. DSPy is a widely used open-source framework (39,000+ GitHub stars on 2026-11-21) for writing such programs and optimizing them. Work on its optimizers, adapters and model plumbing, and measure accuracy gained against tokens and dollars spent. Two tracks: an open-source track in DSPy and a self-contained track that needs no upstream merge.

**Difficulty: Intermediate**

**Skills to start:** Python, basic machine learning (train/dev/test splits, overfitting, metrics), calling an LLM API, basic statistics (means, confidence intervals).

**Why it is worth solving.** Automatic prompt optimization ships across the industry. OpenAI offers a [prompt optimizer](https://platform.openai.com/docs/guides/prompt-optimizer). Google Cloud has a [Vertex AI prompt optimizer](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/prompts/prompt-optimizer). MLflow can [optimize registered prompts](https://mlflow.org/docs/latest/genai/prompt-registry/optimize-prompts/) with a GEPA-based optimizer. The methods differ in what they search and what they cost. BootstrapFewShot collects worked examples from the program's own successful runs. [MIPROv2](https://arxiv.org/abs/2406.11695) searches instructions and examples together, using Bayesian optimization. [GEPA](https://arxiv.org/abs/2507.19457) has a model read its own failures and rewrite the prompts. The GEPA paper reports beating reinforcement-learning fine-tuning (GRPO) "by 6% on average and by up to 20%, while using up to 35x fewer rollouts." The hard parts are telling real gains apart from noise on small dev sets, counting the full cost of an optimization run, and keeping an optimized program working when the model or provider changes.

**What students learn (technical)**

- LM programs as modules with typed signatures, and how one program is compiled into prompts for different models ([DSPy paper](https://arxiv.org/abs/2310.03714); [language models in DSPy](https://dspy.ai/learn/programming/language_models/))
- Few-shot bootstrapping: building demonstrations from traces that pass a metric ([BootstrapFewShot](https://dspy.ai/api/optimizers/BootstrapFewShot/))
- Searching instructions and demonstrations together with Bayesian optimization, and assigning credit across steps of a multi-stage program ([MIPROv2](https://dspy.ai/api/optimizers/MIPROv2/))
- Reflective prompt evolution: using failure traces and text feedback, with Pareto selection between candidates ([GEPA in DSPy](https://dspy.ai/api/optimizers/GEPA/overview/); [gepa-ai/gepa](https://github.com/gepa-ai/gepa))
- Multi-hop retrieval-augmented generation: query rewriting, repeated retrieval and answer synthesis ([multi-hop search tutorial](https://dspy.ai/tutorials/multihop_search/))
- Evaluation design: metric choice, dev-set overfitting, variance across seeds, and paired comparisons ([Evaluate](https://dspy.ai/api/evaluation/Evaluate/))
- Cost accounting: tokens per optimization run and per query, prompt caching ([Anthropic prompt caching](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching)), and provider routing through [LiteLLM](https://github.com/BerriAI/litellm)

**Track A: open source (DSPy)**

- *Work area, not a fixed issue list.* DSPy is growing. Issues and pull requests not written by bots went from 370 (May–Jul 2026) to 565 (Aug–Oct), with 162 more in November 1–21. New issues arrive at about 35 a month. On 2026-11-21, 196 of 352 open issues had no assignee and no linked open pull request.
- *Who reviews.* Maintainers with commit access review and merge outside work: 213 pull requests were merged in Aug–Oct, and 52 of them came from 45 authors without commit access.
- *Contribution rules.* DSPy asks contributors to open an issue and discuss a change before coding, except for simple bug or documentation fixes ([CONTRIBUTING](https://github.com/stanfordnlp/dspy/blob/main/CONTRIBUTING.md)). The issues below are examples: pick yours in week 1 and post a short design on feature issues before writing code.
- *Example open, unassigned issues (2026-11-21):* [#10484 let users give GEPA's reflection model extra instructions when it rewrites prompts](https://github.com/stanfordnlp/dspy/issues/10484) · [#10591 measure the old image-aware instruction proposer against GEPA's new default proposer before removing it](https://github.com/stanfordnlp/dspy/issues/10591) · [#9870 let MIPROv2 use the reasons examples failed when it proposes new instructions](https://github.com/stanfordnlp/dspy/issues/9870) · [#9001 let GEPA accept a metric written as an async function](https://github.com/stanfordnlp/dspy/issues/9001) · [#10631 make DSPy's LiteLLM and GEPA dependencies work on Python 3.15](https://github.com/stanfordnlp/dspy/issues/10631)
- *Work:* take two or three issues to merged pull requests. Bug fixes need a reproducer and a regression test in DSPy's [test suite](https://github.com/stanfordnlp/dspy/tree/main/tests) that fails before the fix. Optimizer changes such as #10484, #10591 or #9870 need a before-and-after run on a fixed program, dataset and seed set, reporting both accuracy and cost.
- *Deliverables:* merged fixes with tests; before-and-after accuracy and token-cost measurements.

**Track B: self-contained**

- Build a multi-hop RAG program in DSPy for [HotpotQA](https://hotpotqa.github.io) questions: query generation, two or three retrieval hops over a Wikipedia index (BM25 or [ColBERT](https://arxiv.org/abs/2004.12832)), then answer generation. Load the questions with DSPy's `HotPotQA` dataset class, and fix a train split (about 200 questions), a dev split (about 300) and a test split (about 500) for the whole project.
- Optimize it with BootstrapFewShot, MIPROv2 and GEPA at two budget levels (`auto="light"` and `auto="medium"` for MIPROv2 and GEPA; 4 and 8 demonstrations for BootstrapFewShot), on one small and one large model, with three seeds each.
- Budget: plan for about US$400 in LLM API credits per team, enough for 36 optimization runs (3 optimizers × 2 budgets × 2 models × 3 seeds) plus test and transfer evaluation. Cap each optimization run at US$10, and have the harness stop a run when its logged spend reaches the cap. DSPy's documentation puts a typical simple optimization run at "on the order of $2 USD" ([optimizers guide](https://github.com/stanfordnlp/dspy/blob/main/docs/docs/learn/optimization/optimizers.md)). Run the small model first and spend on the large model only after the harness is stable.
- Log every model call. Report the tokens, dollars and wall-clock time of each optimization run, and the tokens per query of each optimized program at inference.
- Check whether the gains transfer: re-run each optimized program on a model it was not optimized for, and on [FRAMES](https://huggingface.co/datasets/google/frames-benchmark), a held-out set used only for this final test, never during optimization.
- *Deliverables:* the program and harness with tests; a report on accuracy against optimization cost and inference cost, with confidence intervals for each optimizer, budget and model.

**Timeline**

1. Weeks 1–2: install DSPy, run the [multi-hop search tutorial](https://dspy.ai/tutorials/multihop_search/) and one optimizer end to end ([optimizers overview](https://dspy.ai/learn/optimization/optimizers/)). Claim issues (Track A) or set up the retrieval index and data splits (Track B).
2. Weeks 3–5: reproduce the chosen issues and post designs (Track A), or build the program, metrics, call logging and the per-run spend cap (Track B).
3. Weeks 6–9: fix the issues with tests (Track A), or run the three optimizers across budgets, models and seeds (Track B).
4. Weeks 10–11: finish review on the pull requests and report before-and-after runs (Track A), or measure transfer to other models and to FRAMES, with confidence intervals (Track B).
5. Week 12: write up.

**Industry benchmark.** [HotpotQA](https://hotpotqa.github.io) ([paper](https://arxiv.org/abs/1809.09600)): multi-hop Wikipedia questions scored by exact match and F1. Both the MIPROv2 and GEPA papers use it, so results can be compared with theirs. [FRAMES](https://huggingface.co/datasets/google/frames-benchmark) ([paper](https://arxiv.org/abs/2409.12941)) has 824 questions that need facts from several Wikipedia articles, and it tests retrieval and reasoning together. Report accuracy alongside optimization tokens, dollars and per-query cost, with confidence intervals across seeds, not single runs.

**Team.** One student owns retrieval, data splits and call logging, one the fixes or the optimizer runs, and one evaluation, statistics and the write-up. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Databricks](https://job-boards.greenhouse.io/databricks/jobs/8940421002), [Scale AI](https://job-boards.greenhouse.io/scaleai/jobs/4728014005)
- *India:* [Databricks](https://job-boards.greenhouse.io/databricks/jobs/8924868002), [MongoDB](https://job-boards.greenhouse.io/mongodb/jobs/8107301)
- *Indian startups in this area:* [Shamrock AI](https://inc42.com/buzz/shamrock-ai-bags-5-mn-to-help-enterprises-deploy-ai-agents-reliably/), [Lyzr](https://inc42.com/buzz/lyzr-secures-8-mn-to-help-enterprises-build-custom-ai-agents/)
- *Job listings, November 2026:* LLM: US 7,914, India 22,402 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: LLMs 11.3% → 13.0% and LLM evaluation 1.7% → 4.3% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for applied AI engineer, LLM evaluation and AI platform roles. Barrier: medium (Python, evaluation statistics and keeping API spend within budget).
