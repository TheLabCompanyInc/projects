# Domain randomization for contact-rich insertion: fixed, wide and automatic ranges compared in Isaac Lab

**12 weeks · GPU only.** A policy trained in simulation meets a real robot whose friction, masses, controller gains and sensor noise differ from the simulator's. Domain randomization trains the policy across a range of these values so that the real ones fall inside what it has seen. If the range is too narrow, the policy breaks on the robot. If it is too wide, the policy becomes slow and cautious or fails to learn. Train peg, rod, gear and nut insertion policies on the NIST Assembly Task Board 1 in Isaac Lab. Compare fixed, wider and automatic (curriculum) randomization, and measure each on perturbations held out from training. Two tracks: an open-source track in Isaac Lab and a self-contained track that needs no upstream merge.

**Difficulty: Intermediate**

**Skills to start:** Python, PyTorch, reinforcement learning basics (PPO), basic rigid-body physics (mass, friction, contact).

**Why it is worth solving.** Policies for contact-rich assembly that transfer to real robots with no real-world training depend on randomization. NVIDIA's gear-assembly policy randomized joint friction, damping, controller gains and observation noise ([NVIDIA](https://developer.nvidia.com/blog/bridging-the-sim-to-real-gap-for-industrial-robotic-assembly-applications-using-nvidia-isaac-lab/)). FORGE pairs a dynamics randomization scheme with a force threshold to insert snap-fit connectors and assemble a planetary gear ([arXiv 2408.04587](https://arxiv.org/abs/2408.04587)). Robotics companies hire for this decision: Apptronik's sim-to-real engineer owns the "domain randomization strategies" for zero-shot transfer ([posting](https://job-boards.greenhouse.io/apptronik/jobs/6239438004)), and 1X's simulation engineer decides "which discrepancies to model faithfully and which to randomize over" ([posting](https://jobs.ashbyhq.com/1x/bd7452e9-1f5a-4e49-b468-2ad98c20e2c3)). The hard part is choosing the ranges. Wide randomization makes a policy robust but "notoriously leads to overly conservative policies" ([DORAEMON, arXiv 2311.01885](https://arxiv.org/abs/2311.01885)), and ranges are usually tuned by trial and error. A controlled comparison on a standard benchmark, scored on conditions the policy never trained on, gives a measured answer.

**What students learn (technical)**

- What to randomize and when: friction, mass, inertia, centre of mass, actuator gains, joint parameters and gravity, applied at startup, at reset or at intervals ([Isaac Lab event terms](https://github.com/isaac-sim/IsaacLab/blob/main/source/isaaclab/isaaclab/envs/mdp/events.py), [managers](https://isaac-sim.github.io/IsaacLab/main/source/api/lab/isaaclab.managers.html))
- Dynamics randomization for transfer ([arXiv 1710.06537](https://arxiv.org/abs/1710.06537)), and the trade-off between robustness and conservative behaviour as ranges widen ([DORAEMON](https://arxiv.org/abs/2311.01885))
- Automatic randomization: widening ranges only while the policy succeeds ([ADR, arXiv 1910.07113](https://arxiv.org/abs/1910.07113)), as in the success-gated scheduler in Isaac Lab's NIST environments ([curriculums.py](https://github.com/isaac-sim/IsaacLab/blob/main/source/isaaclab_tasks/isaaclab_tasks/contrib/nist/mdp/curriculums.py))
- Reinforcement learning for tight-tolerance insertion with thousands of parallel GPU environments ([IndustReal, arXiv 2305.17110](https://arxiv.org/abs/2305.17110), [rsl_rl](https://github.com/leggedrobotics/rsl_rl))
- Evaluation design: perturbations outside the training ranges, a second physics engine as a stand-in for the reality gap ([PhysX↔Newton transfer](https://isaac-sim.github.io/IsaacLab/v3.0.0/source/how-to/transfer_policies_between_physx_and_newton.html)), multiple seeds and confidence intervals
- Ablation: removing one randomized parameter at a time to find which ones matter

**Track A: open source (Isaac Lab)**

- *Work area, not a fixed issue list.* Isaac Lab is growing. Issues and pull requests not written by bots went from 1,338 (May–Jul 2026) to 1,953 (Aug–Oct), and issues alone from 127 to 170. 43 of 152 open issues had no assignee on 2026-11-21. Outside contributors are merged: 25 of the last 73 merged pull requests came from authors who are not collaborators ([contributing guide](https://isaac-sim.github.io/IsaacLab/main/source/refs/contributing.html)). Issues get claimed quickly, and some below already have a volunteer in the comments. Read each thread, then pick and announce yours in week 1.
- *Example open, unassigned issues (2026-11-21):* [#7451 standardized robot fault injection for robustness evaluation](https://github.com/isaac-sim/IsaacLab/issues/7451) · [#8672 CUDA error after repeated scene and camera rebuilds](https://github.com/isaac-sim/IsaacLab/issues/8672)
- *Issue supply.* Isaac Lab issues often get a pull request within days (it closed about 140 issues a month in Aug–Oct 2026, and only a handful of relevant open issues had no linked pull request on 2026-11-21). Check new issues weekly, and treat this project's own work item below as the main deliverable.
- *Work:* take two or three issues to merged pull requests with tests. #7451 is closest to this project: a fault-injection layer is a reusable held-out perturbation suite. A design is already under discussion on the issue, so agree a share of the work there before writing code. Use the fixes in your own evaluation and measure held-out success before and after where it applies.
- *Deliverables:* merged fixes with tests; the randomization comparison below, run on Isaac Lab's NIST environments.

**Track B: self-contained**

- Use Isaac Lab's NIST Task Board 1 environment ([contrib/nist](https://github.com/isaac-sim/IsaacLab/tree/main/source/isaaclab_tasks/isaaclab_tasks/contrib/nist)) with two or three of its peg, rod, gear and nut presets on the Franka arm. Its defaults randomize part friction between 0.4 and 1.0. A scheduler raises difficulty when mean success exceeds 80% and ramps gravity in from zero.
- Train four strategies with the same compute budget and several seeds each:
  - Fixed default ranges.
  - Fixed wider ranges for friction, mass, actuator gains, observation noise and initial pose offset.
  - A success-gated curriculum that widens all ranges.
  - Optionally, an entropy-maximizing schedule after DORAEMON.
- Build a held-out test set: values beyond every training range, combined shifts, action delay, and the same policy run on the `newton_mjwarp` physics preset after training on PhysX. Then remove randomized parameters one at a time to rank them.
- *Deliverables:* reproducible training configurations for each strategy; the held-out test set; a report on in-distribution and held-out success with confidence intervals, insertion time, cross-engine success and the parameter ranking.

**Timeline**

1. Weeks 1–2: install Isaac Lab 3.0 ([release](https://github.com/isaac-sim/IsaacLab/releases/tag/v3.0.0)), train one NIST preset with the default randomization, and time one training run to size the seed budget; land one small fix (Track A).
2. Weeks 3–4: build the held-out perturbation suite and an evaluation script with fixed seeds; post designs on the chosen issues (Track A).
3. Weeks 5–8: train the fixed, wide and curriculum strategies on each chosen preset (Track B), or fix the chosen issues with tests and run the same comparison (Track A).
4. Week 9: ablate randomized parameters one at a time; run the PhysX-to-Newton test.
5. Weeks 10–11: run the full held-out evaluation with confidence intervals; optionally run the best and worst policies in one borrowed session on a real arm.
6. Week 12: write up.

**Industry benchmark.** The NIST Assembly Task Board 1 ([NIST](https://www.nist.gov/el/intelligent-systems-division-73500/robotic-grasping-and-manipulation-assembly/assembly), [performance measures, Frontiers 2022](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2022.999348/full)) in its Isaac Lab form. AlphaNIST reports 98.2% training success across all 20 board tasks in simulation with one policy ([arXiv 2610.13354](https://arxiv.org/abs/2610.13354)). Report success rate and insertion time per strategy, both in distribution and on held-out perturbations, and success after transfer from PhysX to Newton.

**Team.** One student owns the environments and the held-out perturbation suite, one training, and one the randomization strategies and analysis. Each student needs one GPU at the [Isaac Sim minimum](https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html) (GeForce RTX 4080 16 GB) or a cloud L4 or A10. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Apptronik](https://job-boards.greenhouse.io/apptronik/jobs/6239438004), [1X](https://jobs.ashbyhq.com/1x/bd7452e9-1f5a-4e49-b468-2ad98c20e2c3), [Agility Robotics](https://job-boards.greenhouse.io/agilityrobotics/jobs/6127693004), [Dyna Robotics](https://jobs.ashbyhq.com/dyna-robotics/942cd530-b2b7-4141-8aaa-d844175e26ac)
- *India:* [NVIDIA](https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite/job/India-Bengaluru/Senior-Software-Engineer---Applied-Research-in-Robotics_JR2021411), [Intel](https://intel.wd1.myworkdayjobs.com/External/job/India-Bangalore/Robotics-and-Physical-AI-Developer-Support-Engineer_JR0288519)
- *Indian startups in this area:* [CynLr](https://jobs.ashbyhq.com/cynlr/376f9df8-a77e-45f1-bf5c-1647506074a1)
- *Job listings, November 2026:* robotics: US 4,618, India 7,283 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: robotics 2.3% → 4.5% and simulation 1.3% → 1.7% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).


**Job fit.** High for robot-learning, sim-to-real and robotics simulation roles. Barrier: medium (reinforcement learning at scale on one GPU, and careful evaluation).
