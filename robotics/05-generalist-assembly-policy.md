# Generalist assembly policy: distilling specialists into one policy for unseen parts

**6 months · GPU only.** A robot that assembles parts usually runs one learned policy per part pair, trained in simulation for that peg, gear or connector. Every new part means training another policy. A generalist is one policy that handles many parts, and the open question is whether it can assemble parts it never trained on. Train specialist policies on AutoMate's 100 simulated assemblies in Isaac Lab, distill them into one generalist, and measure its success on assemblies held out from training against the published AutoMate and SRSA results. Two tracks: an open-source track in Isaac Lab and a self-contained track that needs no upstream merge.

**Difficulty: Advanced**

**Skills to start:** Python, PyTorch, reinforcement learning and imitation learning basics, running training jobs on one or more GPUs.

**Why it is worth solving.** Factories that build many product variants cannot afford a new policy for each part. NIST designed its assembly task boards to measure robots on this kind of varied, close-tolerance work ([Frontiers 2022](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2022.999348/full)). Across the industry, robot learning is moving toward generalist policies: open models such as π0 ([openpi](https://github.com/Physical-Intelligence/openpi), [arXiv 2410.24164](https://arxiv.org/abs/2410.24164)) and NVIDIA's GR00T ([Isaac GR00T](https://github.com/NVIDIA/Isaac-GR00T)), and Google DeepMind's [Gemini Robotics](https://deepmind.google/models/gemini-robotics/), which claims to adapt to unfamiliar situations. Contact-rich assembly is where this is hardest to measure and where public numbers exist. AutoMate's specialists reached 86.5% zero-shot real-robot success over 20 assemblies and 200 trials, and its generalist, which covers 20 assemblies, reached 84.5% ([arXiv 2407.08028](https://arxiv.org/abs/2407.08028)). SRSA retrieves and fine-tunes specialist skills for 10 held-out assemblies, reaching 82.6% average success against 69.4% for AutoMate ([arXiv 2503.04538](https://arxiv.org/abs/2503.04538), [code](https://github.com/NVlabs/SRSA)). A generalist that works on unseen parts without per-part fine-tuning is still open.

**What students learn (technical)**

- Reinforcement learning for contact-rich manipulation at scale: PPO with thousands of parallel simulated environments, reward design and curricula ([IndustReal, arXiv 2305.17110](https://arxiv.org/abs/2305.17110))
- Policy distillation from specialists into a generalist: behavior cloning, then DAgger, where the student is trained on states it visits itself and labelled by the teachers ([arXiv 1011.0686](https://arxiv.org/abs/1011.0686)), then RL fine-tuning
- Generalization to unseen geometry: held-out splits, part-geometry features, and zero-shot against few-shot evaluation
- Skill retrieval and adaptation as a baseline: choosing a related specialist and fine-tuning it on a new task (SRSA)
- Simulating contact with GPU physics engines: collision geometry, contact parameters, and how one physics backend differs from another ([Isaac Lab](https://github.com/isaac-sim/IsaacLab), [Newton](https://github.com/newton-physics/newton))
- Training many heterogeneous assets in one scene ([multi-asset spawning](https://isaac-sim.github.io/IsaacLab/main/source/how-to/multi_asset_spawning.html))
- Fair evaluation: success over many seeds and trials, equal fine-tuning budgets, and reporting variance

**Track A: open source (Isaac Lab)**

- *Work area, not a fixed issue list.* Isaac Lab is growing. Issues and pull requests not written by bots went from 1,338 (May–Jul 2026) to 1,953 (Aug–Oct), and issues alone from 127 to 170. 43 of its 152 open issues had no assignee on 2026-11-21, and outside pull requests are merged regularly. Issues get claimed quickly, so the issues below are examples: pick and announce yours in week 1.
- *Example open, unassigned issues (2026-11-21):* [#7488 ship the shared environment-test helpers](https://github.com/isaac-sim/IsaacLab/issues/7488) · [#7938 OpenArm assets with unauthored masses and fixed joints exported as revolute](https://github.com/isaac-sim/IsaacLab/issues/7938) · [#8186 consolidate Franka Panda configurations after the flat-asset migration](https://github.com/isaac-sim/IsaacLab/issues/8186)
- *Issue supply.* Isaac Lab issues often get a pull request within days (it closed about 140 issues a month in Aug–Oct 2026, and only a handful of relevant open issues had no linked pull request on 2026-11-21). Check new issues weekly, and treat this project's own work item below as the main deliverable.
- *Work:* the AutoMate assembly task in Isaac Lab trains one assembly per run (`assembly_id` in [assembly_tasks_cfg.py](https://github.com/isaac-sim/IsaacLab/blob/main/source/isaaclab_tasks/isaaclab_tasks/contrib/automate/assembly_tasks_cfg.py)) and configures only PhysX ([assembly_env_cfg.py](https://github.com/isaac-sim/IsaacLab/blob/main/source/isaaclab_tasks/isaaclab_tasks/contrib/automate/assembly_env_cfg.py)). Propose on an issue, then build, a multi-assembly version of the task that a generalist can train on, and if time allows a Newton preset for it. Alongside it, take two or three issues like those above to merged pull requests with tests. Use the upstream task to train the generalist and evaluate it on held-out assemblies.
- *Deliverables:* merged pull requests with tests; a generalist trained on the upstream task; held-out success compared with specialists.

**Track B: self-contained**

- Hardware: two or three GPUs shared across the team, each a GeForce RTX 4080 16 GB or better (the [Isaac Sim minimum](https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html)), or cloud L4 or A10 instances.
- Set up SRSA's released code with the versions its README pins (Isaac Lab 2.3.0, Isaac Sim 5.1), and use its split of 90 training and 10 held-out assemblies.
- Train specialists for the training assemblies, distill them into one generalist with behavior cloning, then DAgger and RL fine-tuning, following AutoMate. [IndustRealLib](https://github.com/NVlabs/industreallib) and [rl_games](https://github.com/Denys88/rl_games) serve as references.
- Evaluate on the held-out assemblies in two settings: zero-shot, and with the same per-assembly fine-tuning budget SRSA uses. Then test one change aimed at unseen parts, such as part-geometry features in the observation.
- *Deliverables:* the training and evaluation code with tests; a report of success on training and held-out assemblies for specialists, the generalist and SRSA, with seeds, trial counts and variance.

**Timeline**

1. Month 1: install Isaac Lab, run the [AutoMate tasks](https://github.com/isaac-sim/IsaacLab/tree/main/source/isaaclab_tasks/isaaclab_tasks/contrib/automate) and reproduce specialists for a few assemblies; land one small fix (Track A) or set up SRSA's code and split (Track B).
2. Month 2: post a design for the multi-assembly task (Track A) or reproduce SRSA's held-out baseline (Track B).
3. Month 3: train specialists for the training assemblies; build the multi-assembly task (Track A).
4. Month 4: distill the generalist with behavior cloning, then DAgger and RL fine-tuning.
5. Month 5: evaluate on held-out assemblies zero-shot and with equal fine-tuning budgets; test one change aimed at unseen parts.
6. Month 6: re-run on a second physics backend if a Newton preset exists; release the code; write up.

**Industry benchmark.** AutoMate's published results on its 100-assembly dataset: 86.5% specialist and 84.5% generalist zero-shot real-robot success over 20 assemblies and 200 trials ([arXiv 2407.08028](https://arxiv.org/abs/2407.08028)). SRSA's held-out results on 10 unseen assemblies: 82.6% average success after fine-tuning against 69.4% for AutoMate, with released code ([arXiv 2503.04538](https://arxiv.org/abs/2503.04538), [code](https://github.com/NVlabs/SRSA)). Report success on the same held-out split, zero-shot and at equal fine-tuning budgets, with seeds and trial counts.

**Team.** One student owns the specialists and training infrastructure, one the generalist, and one evaluation and baselines. About 15–20 hours a week each.

**Who's hiring**

- *US:* [Standard Bots](https://jobs.ashbyhq.com/StandardBots/a3cd1d01-66a1-4d2d-9017-876532f4f68c), [Dyna Robotics](https://jobs.ashbyhq.com/dyna-robotics/942cd530-b2b7-4141-8aaa-d844175e26ac), [Apptronik](https://boards.greenhouse.io/apptronik/jobs/6236582004)
- *India:* [NVIDIA](https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite/job/India-Bengaluru/Senior-Software-Engineer---Applied-Research-in-Robotics_JR2021411), [Skild AI](https://job-boards.greenhouse.io/skildai-careers/jobs/5263541008)
- *Indian startups in this area:* [Mowito](https://lucidityinsights.com/news/mowito-lands-us3m-pre-seed), [CynLr](https://entrackr.com/fintrackr/cynlr-raises-10-mn-in-series-a-funding-round-7479822)
- *Job listings, November 2026:* robotics: US 4,618, India 7,283 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: robotics 2.3% → 4.5% and simulation 1.3% → 1.7% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Paper potential: Yes (workshop).** AutoMate's generalist covers 20 assemblies, and SRSA fine-tunes on each unseen one. Whether one distilled generalist matches SRSA on held-out assemblies, zero-shot or at an equal fine-tuning budget, is an open, measurable question that suits an IROS or ICRA workshop.

**Job fit.** High for robot learning, manipulation and simulation research-engineer roles. Barrier: high (large-scale RL, distillation and GPU simulation).
