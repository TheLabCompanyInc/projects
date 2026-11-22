# Differentiable actuator identification: fitting friction, damping and gains with gradients on the GPU

**12 weeks · GPU and one servo bench.** A simulated robot moves like the real one only if its motors are modelled well. That means friction that resists the start of motion, damping that grows with speed, and a controller whose gains, delays and torque limits match the real drive. Today these parameters are usually fitted by black-box search: try many parameter sets and keep the best. A differentiable simulator gives the gradient of the prediction error with respect to every parameter, so fitting can follow the slope instead. Build gradient-based identification of servo actuator models on a GPU simulator, find where gradients help and where friction's stick-slip breaks them, and compare against published models. Two tracks: an open-source track in Newton and a self-contained track that needs no upstream merge.

**Difficulty: Advanced**

**Skills to start:** Python, numerical optimization (gradient descent, least squares), rigid-body dynamics basics (torque, inertia), linear algebra.

**Why it is worth solving.** Actuator models are one of the largest gaps between simulation and real robots. Policies for legged robots transferred to hardware once an actuator model was added, whether learned ([Hwangbo et al. 2019](https://arxiv.org/abs/1901.08652)) or analytic ([Tan et al. 2018](https://arxiv.org/abs/1804.10332)). Extended friction models predict real servos much better than the Coulomb-plus-viscous model in most simulators ([ICRA 2025, arXiv 2410.08650](https://arxiv.org/abs/2410.08650); [BAM](https://github.com/Rhoban/bam)). The simulators are adding these models now. Isaac Lab ships ideal PD, DC motor, actuator network and BAM servo models ([actuators](https://isaac-sim.github.io/IsaacLab/main/source/api/lab/isaaclab.actuators.html)). Newton, contributed by Disney Research, Google DeepMind and NVIDIA ([Linux Foundation](https://www.linuxfoundation.org/press/linux-foundation-announces-contribution-of-newton-by-disney-research-google-deepmind-and-nvidia-to-accelerate-open-robot-learning)), has an actuator library designed for differentiability ([actuators](https://newton-physics.github.io/newton/latest/concepts/actuators.html)). Fitting is still done mostly by black-box search: BAM's pipeline uses CMA-ES through Optuna ([fit.py](https://github.com/Rhoban/bam/blob/main/bam/fit.py)). The hard parts are dry friction, whose force jumps at zero velocity and has no useful gradient there, and making gradient fits as reliable as black-box ones.

**What students learn (technical)**

- Actuator models: PD and PID drives, DC motors with back-EMF, gear ratio and rotor inertia (armature), command delay and torque saturation ([Newton actuators](https://github.com/newton-physics/newton/tree/main/newton/_src/actuators))
- Friction models: Coulomb, viscous, Stribeck, load-dependent and static against dynamic friction, and why stick-slip is non-smooth ([BAM docs](https://bam.readthedocs.io/en/latest/))
- Differentiable simulation: reverse-mode gradients through a multi-step rollout on a tape, memory cost per step, and which solvers support it ([Warp differentiability](https://nvidia.github.io/warp/stable/user_guide/differentiability.html), [Newton solvers](https://newton-physics.github.io/newton/latest/solvers/index.html))
- Gradient-based against black-box identification: loss landscapes, smoothing of non-smooth terms, multiple shooting, local minima, and the covariance matrix adaptation evolution strategy (CMA-ES) ([pycma](https://github.com/CMA-ES/pycma))
- Identifiability and experiment design: which trajectories excite which parameters, and validation on held-out trajectories
- Running thousands of parameter sets in parallel on one GPU, and measuring fit time and accuracy

**Track A: open source (Newton)**

- *Work area, not a fixed issue list.* Newton is growing. Issues and pull requests not written by bots went from 1,034 (May–Jul 2026) to 1,259 (Aug–Oct). Pull requests drove the growth: issues alone went from 352 to 315. 166 open issues had no assignee on 2026-11-21. Outside contributors are merged: of the pull requests opened in Aug–Oct, 112 came from 49 authors outside the organization's members. Actuators have their own label, and BAM drive and backlash support was merged in November ([PR #4504](https://github.com/newton-physics/newton/pull/4504)). The issues below are examples. Pick and announce yours in week 1.
- *Example open, unassigned issues (2026-11-21):* [#5220 BAM friction models for actuators](https://github.com/newton-physics/newton/issues/5220) · [#3560 static and dynamic joint friction, compared with PhysX](https://github.com/newton-physics/newton/issues/3560) · [#4099 default joint-limit gains depend on joint inertia, and the override constants are private](https://github.com/newton-physics/newton/issues/4099) · [#3699 position drive on a ball joint is unstable away from the identity rotation](https://github.com/newton-physics/newton/issues/3699) · [#5488 battery prims read attributes their schema does not define](https://github.com/newton-physics/newton/issues/5488)
- *Work:* add extended friction (Stribeck, load-dependent, static and dynamic) to Newton's actuators with tests, building on the merged BAM drive. Agree a design on #5220 first, and keep at least one form usable inside a differentiable rollout. Add an identification example in the style of the [diffsim examples](https://github.com/newton-physics/newton/tree/main/newton/examples/diffsim). Follow the [development guide](https://newton-physics.github.io/newton/latest/guide/development.html).
- *Deliverables:* merged pull requests with tests; an identification example; torque and trajectory prediction error before and after the new friction models.

**Track B: self-contained**

- Build an identification toolkit on [NVIDIA Warp](https://github.com/NVIDIA/warp) (or [MJX](https://mujoco.readthedocs.io/en/stable/mjx.html) in JAX). It should simulate a servo on a pendulum bench and a 2-joint arm, and model drive gains, back-EMF, armature, delay, and Coulomb, viscous and Stribeck friction. It should fit them by gradient through the rollout.
- Record trajectories on the bench under several loads and commands. Fit each model three ways: gradient descent, CMA-ES, and a hybrid (CMA-ES to start, gradients to refine). Smooth the friction terms during fitting and measure the effect.
- Use the GPU to fit many initial guesses and many trajectories in parallel, and report accuracy against wall-clock time.
- *Deliverables:* the toolkit with tests; a report on prediction error, fit time and failure cases for each model and method.

**Hardware and tools**

- One GPU per student: any NVIDIA GeForce RTX card, 20-series or newer, with 8 GB of VRAM or more, including laptop GPUs
- One servo on a pendulum bench, as in the BAM paper: a ROBOTIS Dynamixel [MX-64](https://emanual.robotis.com/docs/en/dxl/mx/mx-64-2/) or MX-106, or a Feetech STS3215, the servo in the low-cost [SO-101](https://github.com/TheRobotStudio/SO-ARM100) arm. BAM publishes models for all three ([params](https://github.com/Rhoban/bam/tree/main/bam/params))
- [Newton](https://github.com/newton-physics/newton) (gradients from its semi-implicit and Featherstone solvers; its MuJoCo solver is not differentiable, and [MuJoCo Warp](https://github.com/google-deepmind/mujoco_warp) differentiability is in progress, [#500](https://github.com/google-deepmind/mujoco_warp/issues/500)), [MuJoCo](https://github.com/google-deepmind/mujoco), [BAM](https://github.com/Rhoban/bam), [pycma](https://github.com/CMA-ES/pycma), and optionally [LeRobot](https://github.com/huggingface/lerobot) with the [SO-101 model](https://github.com/google-deepmind/mujoco_menagerie/tree/main/robotstudio_so101) for a closed-loop test

**Timeline**

1. Weeks 1–2: build the pendulum bench and record trajectories; reproduce BAM's fit for the same servo; run Newton's diffsim examples and get a gradient through a jointed pendulum with an actuator.
2. Weeks 3–4: post a design on the chosen issues (Track A) or build the differentiable servo and arm models (Track B); fit gains and viscous damping by gradient.
3. Weeks 5–8: add Stribeck and load-dependent friction (Track A: upstream with tests); compare gradient, CMA-ES and hybrid fitting.
4. Weeks 9–10: validate on held-out trajectories and on the 2-joint arm; compare with Isaac Lab's actuator models; optionally test the fitted STS3215 model in closed loop on an SO-101.
5. Week 11: measure where gradients fail (stick-slip, backlash, long rollouts) and GPU throughput.
6. Week 12: write up.

**Industry benchmark.** BAM's published models and metric ([ICRA 2025](https://arxiv.org/abs/2410.08650)): mean absolute error of predicted position on held-out pendulum trajectories and on a 2R arm, for its friction models m1 to m6 ([params](https://github.com/Rhoban/bam/tree/main/bam/params), [mae.py](https://github.com/Rhoban/bam/blob/main/bam/mae.py)). Compare the same metric against Isaac Lab's [ideal PD, DC motor and actuator network models](https://isaac-sim.github.io/IsaacLab/main/source/api/lab/isaaclab.actuators.html). Report fit time and the number of simulated rollouts needed by gradient and by CMA-ES fitting.

**Team.** One student owns the bench, recordings and models, one the differentiable fitting (or the Newton pull requests), and one evaluation and baselines. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Apptronik](https://job-boards.greenhouse.io/apptronik/jobs/6188799004), [1X](https://jobs.ashbyhq.com/1x/bd7452e9-1f5a-4e49-b468-2ad98c20e2c3), [Agility Robotics](https://job-boards.greenhouse.io/agilityrobotics/jobs/6242654004)
- *India:* [NVIDIA](https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite/job/India-Bengaluru/Senior-Software-Engineer---Applied-Research-in-Robotics_JR2021411), [Bosch](https://jobs.smartrecruiters.com/BoschGroup/744000162531468)
- *Indian startups in this area:* [General Autonomy](https://inc42.com/buzz/exclusive-robotics-startup-general-autonomy-raises-%e2%82%b932-cr-at-%e2%82%b9280-cr-valuation/), [Perceptyne](https://business-standard.com/companies/start-ups/ai-focused-robotic-startup-perceptyne-secures-3-million-in-seed-funding-124101400488_1.html)
- *Job listings, November 2026:* robotics: US 4,618, India 7,283 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: robotics 2.3% → 4.5% and simulation 1.3% → 1.7% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Paper potential: Yes (workshop).** When gradient-based identification beats black-box search for servo friction models, and when stick-slip makes it fail, is an open, measurable question. It suits a robot-learning or simulation workshop.

**Job fit.** High for robotics simulation, system identification and actuator controls roles. Barrier: high (dynamics, optimization and GPU simulation).
