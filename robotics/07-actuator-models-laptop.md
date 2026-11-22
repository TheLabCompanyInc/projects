# Actuator models on a laptop: servo friction identification for MuJoCo on the CPU

**12 weeks · laptop only, no GPU · one low-cost arm.** A simulated robot arm only behaves like the real one if its motors do. Low-cost hobby servos have friction that changes with speed and load, but simulators model it with two constants: a fixed (Coulomb) friction and a viscous term. Identify extended friction models for the Feetech STS3215, the servo in the open-source SO-101 arm, with the BAM library on a simple pendulum bench. Load the models into MuJoCo on the CPU and show that the simulated arm tracks the real arm more closely than with MuJoCo's default friction. Two tracks: an open-source track in MuJoCo and a self-contained track that needs no upstream merge.

**Difficulty: Beginner to intermediate**

**Skills to start:** Python, basic mechanics (torque, friction, inertia), basic data fitting (least squares), comfort with wiring a servo bus to a USB adapter.

**Why it is worth solving.** Actuator models are a known gap between simulation and real robots. A learned actuator model was key to moving ANYmal's walking policy from simulation to the real robot ([Hwangbo et al. 2019](https://arxiv.org/abs/1901.08652)). Simulation frameworks now ship actuator and identification tools for this reason: Isaac Lab has ideal-PD, DC-motor and learned actuator-network models ([actuators API](https://isaac-sim.github.io/IsaacLab/main/source/api/lab/isaaclab.actuators.html)), and MuJoCo ships a [system identification toolbox](https://github.com/google-deepmind/mujoco/tree/main/python/mujoco/sysid) that fits model parameters to recorded data. For servo friction, BAM showed that Stribeck, load-dependent and quadratic friction models track real servos more closely than the Coulomb-viscous model, on four servos and on 2R arms ([ICRA 2025, arXiv 2410.08650](https://arxiv.org/abs/2410.08650), [library](https://github.com/Rhoban/bam)). The SO-101 is the low-cost arm behind Hugging Face's [LeRobot](https://github.com/huggingface/lerobot). Its MuJoCo model in [Menagerie](https://github.com/google-deepmind/mujoco_menagerie/tree/main/robotstudio_so101) still uses constant damping and friction. BAM's published STS3215 models cover only the 7.4 V servo ([parameters](https://github.com/Rhoban/bam/tree/main/bam/params/feetech_sts3215_7_4V)). The SO-101 kit uses 12 V 1:345 servos in the follower arm and 7.4 V servos geared 1:345, 1:191 and 1:147 in the leader arm ([LeRobot SO-101 guide](https://huggingface.co/docs/lerobot/so101), [kit contents](https://www.seeedstudio.com/SO-ARM101-Low-Cost-AI-Arm-Kit-Pro-p-6427.html)). The 12 V servos and the 1:191 and 1:147 gearings have no BAM models.

**What students learn (technical)**

- Servo actuator models: the position controller, motor torque constant, back-EMF, gearbox armature and command delay
- Friction models: Coulomb-viscous, Stribeck, load-dependent and directional friction, and how BAM's models m1–m6 add these terms ([BAM models](https://bam.readthedocs.io/en/latest/theory/models.html))
- System identification on real hardware: designing excitation trajectories, recording on a pendulum bench, and testing on held-out trajectories
- Fitting without gradients (CMA-ES through [Optuna](https://optuna.org)) and with finite-difference Gauss-Newton (MuJoCo sysid), and when each fails
- How MuJoCo handles joint friction loss, damping and armature in its constraint solver ([computation](https://mujoco.readthedocs.io/en/stable/computation/index.html)), and how BAM updates them each step on the CPU ([BAM in MuJoCo](https://bam.readthedocs.io/en/latest/usage/mujoco_cpu.html))
- Arm-level identification: link mass and inertia, armature, controller gains and delay ([sysid README](https://github.com/google-deepmind/mujoco/tree/main/python/mujoco/sysid))
- Measuring sim-to-real tracking error, and spread across servo units, with honest held-out evaluation

**Track A: open source (MuJoCo)**

- *Work area, not a fixed issue list.* MuJoCo is growing. Issues and pull requests not written by bots went from 164 (May–Jul 2026) to 276 (Aug–Oct), and issues alone from 40 to 82. 110 of 174 open issues had no assignee on 2026-11-21, and 69 pull requests opened in Aug–Oct by people without commit access were merged. These issues are examples; pick and announce yours in week 1, and check each thread for earlier volunteers.
- *Example open, unassigned issues (2026-11-21):* [#2433 implicit integration ignores custom passive forces in qDeriv](https://github.com/google-deepmind/mujoco/issues/2433) · [#2423 confusing interaction of noslip, frictionloss and damping](https://github.com/google-deepmind/mujoco/issues/2423) · [#1697 custom control-range mapping for actuators in MJCF](https://github.com/google-deepmind/mujoco/issues/1697) · [#2735 return applied controls from `mujoco.rollout`](https://github.com/google-deepmind/mujoco/issues/2735) · [#2638 abnormal slip under high-frequency driving force](https://github.com/google-deepmind/mujoco/issues/2638)
- *Work:* reproduce two issues with a small MJCF model and a test, fix them following [CONTRIBUTING](https://github.com/google-deepmind/mujoco/blob/main/CONTRIBUTING.md), and measure the effect on the SO-101 tracking error. Each of these issues touches what this project uses: friction and damping in the solver, servo command mapping, or the rollout API behind MuJoCo sysid. A second upstream target is [BAM](https://github.com/Rhoban/bam), which accepts outside pull requests: contribute the new servo models identified in Track B.
- *Deliverables:* merged fixes with tests; before-and-after measurements.

**Track B: self-contained**

- Build the arm from the SO-101 servo kit ($249.90 list at [Seeed Studio](https://www.seeedstudio.com/SO-ARM101-Low-Cost-AI-Arm-Kit-Pro-p-6427.html); 3D-printed parts not included, files in the [open design](https://github.com/TheRobotStudio/SO-ARM100)) and a pendulum bench for one spare servo.
- Identify BAM models m1–m6 for the servo variants with no published models: the 12 V follower servo and the 7.4 V 1:191 and 1:147 leader servos. Check BAM's published 7.4 V 1:345 models on your own unit, and measure the spread in fitted parameters across at least four units of one variant.
- Identify the arm in MuJoCo sysid (link inertia, armature, controller gains, delay) with BAM friction attached, starting from the Menagerie SO-101.
- Compare joint tracking on the same commands for four simulated arms against the real one: Menagerie defaults, Menagerie with sysid only, BAM's published 7.4 V model, and the fitted models. Then replay a scripted pick-and-place or a LeRobot policy in both and compare outcomes.
- *Deliverables:* fitted parameter files with recording scripts; tracking error per model on held-out trajectories; a pull request adding the new models to BAM.

**Timeline**

1. Weeks 1–2: build the arm and the pendulum bench; install BAM and MuJoCo; reproduce BAM's published STS3215 error with `mae.py` on one recording; pick issues (Track A).
2. Weeks 3–4: record pendulum trajectories at several loads, voltages and speeds; reproduce the chosen issues with tests (Track A).
3. Weeks 5–7: fit m1–m6 per servo variant and compare on held-out trajectories; fix issues (Track A).
4. Weeks 8–9: identify the arm with MuJoCo sysid and attach the fitted friction models.
5. Weeks 10–11: compare real and simulated tracking for each model; replay a task in both.
6. Week 12: submit the BAM pull request; release code and report.

**Industry benchmark.** BAM's published evaluation ([ICRA 2025](https://arxiv.org/abs/2410.08650)): mean absolute position error on held-out pendulum trajectories, Coulomb-viscous (m1) against the extended models, computed with BAM's own `mae.py`, and BAM's published STS3215 parameters as the reference for the 7.4 V servo. At arm level, report joint tracking error on the real SO-101 against the [Menagerie SO-101](https://github.com/google-deepmind/mujoco_menagerie/blob/main/robotstudio_so101/so101.xml) defaults, with MuJoCo sysid's HTML report for each fit. Report results per servo unit and on held-out data.

**Team.** One student owns the hardware, bench and recordings, one the friction fitting and the BAM contribution, and one the MuJoCo arm, sysid and evaluation (plus the Track A fixes). About 12–15 hours a week each.

**Who's hiring**

- *US:* [Apptronik](https://job-boards.greenhouse.io/apptronik/jobs/6240627004), [Agility Robotics](https://job-boards.greenhouse.io/agilityrobotics/jobs/6242659004), [1X](https://jobs.ashbyhq.com/1x/bd7452e9-1f5a-4e49-b468-2ad98c20e2c3)
- *India:* [NVIDIA](https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite/job/India-Bengaluru/Senior-Software-Engineer---Applied-Research-in-Robotics_JR2021411), [Intel](https://intel.wd1.myworkdayjobs.com/External/job/India-Bangalore/Robotics-and-Physical-AI-Developer-Support-Engineer_JR0288519)
- *Indian startups in this area:* [CynLr](https://jobs.ashbyhq.com/cynlr/376f9df8-a77e-45f1-bf5c-1647506074a1)
- *Job listings, November 2026:* robotics: US 4,618, India 7,283 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: robotics 2.3% → 4.5% and simulation 1.3% → 1.7% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for robotics simulation, sim-to-real and controls roles at entry level. Barrier: low to medium (a $250 kit and a laptop).
