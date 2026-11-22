# Contact-rich insertion on a real robot: force-aware policies from two physics engines

**6 months · robot arm with a 6-axis force/torque sensor, a NIST Task Board 1 and a GPU workstation.** A robot that assembles small parts has to push a peg into a hole, mesh a gear or thread a nut. The clearance is a fraction of a millimeter, and contact forces decide whether the part goes in. Policies trained with reinforcement learning in GPU simulation can now do this on real arms without real-world training. But each published result uses one physics engine, and nobody has measured how the choice of engine changes what transfers. Isaac Lab now runs the same tasks on two engines, PhysX and Newton. Train peg, gear and nut insertion policies on each engine, transfer both to a real arm, and score them on NIST Task Board 1. Two tracks: an open-source track in Isaac Lab and a self-contained track that needs no upstream merge.

**Difficulty: Advanced**

**Skills to start:** Python, PyTorch, reinforcement learning basics, ROS 2 and Linux.

**Why it is worth solving.** Factories ran a record 5 million industrial robots in 2025 and installed more than 600,000 new ones that year ([IFR World Robotics 2026](https://ifr.org/ifr-press-releases/news/five-million-robots-now-operate-in-factories-globally)). Assembly of small parts is still mostly hand-programmed, so NIST designed task boards and scoring protocols to measure robot performance on it ([NIST task boards](https://www.nist.gov/el/intelligent-systems-division-73500/robotic-grasping-and-manipulation-assembly/assembly), [Frontiers 2022](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2022.999348/full)). Simulation-trained policies now transfer to real arms for insertion ([IndustReal](https://arxiv.org/abs/2305.17110)), for force-limited assembly under pose uncertainty ([FORGE](https://arxiv.org/abs/2408.04587)) and across many part geometries with no real-world training ([AutoMate](https://arxiv.org/abs/2407.08028)). A single policy trained with only a success reward assembles all 20 Task Board 1 parts in simulation ([AlphaNIST](https://arxiv.org/abs/2610.13354)). That result is in simulation only. At the same time, simulation is moving to more engines. Newton is a Linux Foundation physics engine started by Disney Research, Google DeepMind and NVIDIA, and built on [MuJoCo Warp](https://github.com/google-deepmind/mujoco_warp) ([Newton](https://github.com/newton-physics/newton)). Isaac Lab 3.0 runs tasks on PhysX or Newton and documents moving policies between them ([transfer guide](https://isaac-sim.github.io/IsaacLab/v3.0.0/source/how-to/transfer_policies_between_physx_and_newton.html)). The hard parts are contact accuracy at sub-millimeter clearance, force sensing that matches the real sensor, and a fair real-robot comparison with enough trials to mean something.

**What students learn (technical)**

- Contact simulation for tight fits: collision geometry, signed distance fields, solver iterations and penetration, and how PhysX and Newton (MuJoCo Warp) differ ([backends and presets](https://isaac-sim.github.io/IsaacLab/v3.0.0/source/concepts/backends_and_presets.html))
- Force-aware reinforcement learning: force thresholds, success prediction and dynamics randomization ([FORGE](https://arxiv.org/abs/2408.04587)), and reward and curriculum design for insertion ([IndustReal](https://arxiv.org/abs/2305.17110))
- Sim-to-real transfer: domain randomization over pose, friction, gains and sensor noise; action integration at deployment; and transfer between engines in simulation
- Compliant control on a real arm: impedance and admittance control, force limits, and real-time control loops ([ros2_control](https://github.com/ros-controls/ros2_control))
- Sensing and calibration: 6-axis force/torque signal processing, hand-eye calibration ([easy_handeye2](https://github.com/marcoesposito1988/easy_handeye2)) and comparing simulated with real contact-force profiles
- Experimental design: trial protocols, success rates with confidence intervals, held-out conditions and failure analysis

**Track A: open source (Isaac Lab)**

- *Work area, not a fixed issue list.* Isaac Lab is growing. Issues and pull requests not written by bots went from 1,338 (May–Jul 2026) to 1,953 (Aug–Oct), and issues alone from 127 to 170. 43 open issues had no assignee on 2026-11-21. The contact-rich tasks live in [Forge](https://github.com/isaac-sim/IsaacLab/tree/main/source/isaaclab_tasks/isaaclab_tasks/contrib/forge), [Factory](https://github.com/isaac-sim/IsaacLab/tree/main/source/isaaclab_tasks/isaaclab_tasks/contrib/factory), [AutoMate](https://github.com/isaac-sim/IsaacLab/tree/main/source/isaaclab_tasks/isaaclab_tasks/contrib/automate) and the [NIST task board environments](https://github.com/isaac-sim/IsaacLab/tree/main/source/isaaclab_tasks/isaaclab_tasks/contrib/nist). The NIST environments already select PhysX or Newton. The Forge peg, gear and nut tasks still configure PhysX only, so a Newton preset for them is open work. Issues are claimed quickly, so pick yours, propose the design on an issue and announce it in week 1. The issues below are examples.
- *Example open, unassigned issues (2026-11-21):* [#8889 full-surface contact with two-way coupling on the Newton backend](https://github.com/isaac-sim/IsaacLab/issues/8889) · [#8035 startup cost of Newton collision setup at 16,384 environments](https://github.com/isaac-sim/IsaacLab/issues/8035)
- *Issue supply.* Isaac Lab issues often get a pull request within days (it closed about 140 issues a month in Aug–Oct 2026, and only a handful of relevant open issues had no linked pull request on 2026-11-21). Check new issues weekly, and treat this project's own work item below as the main deliverable.
- *Work:* add a Newton preset to the Forge tasks following Isaac Lab's backend presets, and match PhysX results on each task. Fix one or two issues in the same code with tests. Then train a policy on each backend and deploy both to the real arm, following Isaac Lab's [gear-assembly deployment guide](https://isaac-sim.github.io/IsaacLab/v3.0.0/source/policy_deployment/02_gear_assembly/gear_assembly_policy.html). Sign off commits under the [DCO](https://github.com/isaac-sim/IsaacLab/blob/main/CONTRIBUTING.md).
- *Deliverables:* merged pull requests with tests; a policy per backend; the real Task Board 1 score for each.

**Track B: self-contained**

- Build peg, gear and nut insertion environments in the team's own repository on Isaac Lab's public API, with matching PhysX and Newton configurations. Train a force-aware policy on each engine.
- Check contact realism before going to the robot. Compare simulated force/torque profiles during insertion with real demonstrations recorded on Task Board 1 in [REASSEMBLE](https://arxiv.org/abs/2502.05086) ([data](https://researchdata.tuwien.ac.at/records/0ewrv-8cb44)). Tune contact parameters to close the gap.
- Run the four-way train-and-deploy matrix (train on one engine, test on both) in simulation, then transfer both policies to the real arm and score them on Task Board 1.
- *Deliverables:* the environments and policies with tests; the simulation transfer matrix; real Task Board 1 scores; a report on force-profile error against REASSEMBLE.

**Timeline**

1. Month 1: build the cell and Task Board 1 ([CAD](https://www.nist.gov/document/task-board-1-cad-zip)). A Franka Research 3 matches Isaac Lab's Forge and NIST tasks; a Universal Robots UR3e or UR5e works but means porting the robot. Mount the force/torque sensor (ATI Mini45 or Bota Systems SensONE) and an Intel RealSense D405, log force/torque in ROS 2, complete hand-eye calibration, and build the matching simulated cell.
2. Month 2: reproduce the Forge peg, gear and nut tasks (`IsaacContrib-Forge-PegInsert-Direct`, `-GearMesh-Direct`, `-NutThread-Direct`) on PhysX; land one small fix (Track A) or set up the team's own environments (Track B).
3. Month 3: build the Newton preset for the Forge tasks and submit it upstream (Track A), or build matching Newton configurations and the REASSEMBLE force-profile comparison (Track B).
4. Month 4: train a policy on each backend with randomization over pose, friction, gains and sensor noise; run the four-way transfer matrix in simulation; deploy each policy to the real arm under force limits.
5. Month 5: run the Task Board 1 protocol, 32 trials per policy, and record score, completion time and failures.
6. Month 6: test held-out conditions (a new clearance and a new part); release the code; write up.

**Industry benchmark.** The NIST [Task Board 1 benchmark](https://www.nist.gov/document/benchmarknistassemblytaskboard1v10): assembly scored out of 120 points, over 32 trials, reporting percent assembled and the mean, standard deviation and 95% confidence interval of completion time. Compare simulation success with [AutoMate](https://arxiv.org/abs/2407.08028), whose zero-shot real transfer matched or beat simulation, and with [AlphaNIST](https://arxiv.org/abs/2610.13354), which reports 98.2% training success across all 20 Task Board 1 parts in simulation.

**Team.** One student owns the cell, ROS 2, the force/torque sensor and real trials; one the simulated tasks, the Newton preset or configurations, and the force-profile comparison; and one the policies, training and NIST scoring. About 15–20 hours a week each, plus lab sessions.

**Who's hiring**

- *US:* [Apptronik](https://job-boards.greenhouse.io/apptronik/jobs/6239438004), [Agility Robotics](https://job-boards.greenhouse.io/agilityrobotics/jobs/6242659004), [1X](https://jobs.ashbyhq.com/1x/bd7452e9-1f5a-4e49-b468-2ad98c20e2c3)
- *India:* [Skild AI](https://job-boards.greenhouse.io/skildai-careers/jobs/5263541008), [CynLr](https://jobs.ashbyhq.com/cynlr/f87863a4-5c5b-49fa-807e-a8bd9f6de18b)
- *Indian startups in this area:* [Perceptyne](https://entrackr.com/2024/10/deeptech-robotics-startup-perceptyne-raises-3-mn-in-seed-round), [Armatrix](https://www.outlookbusiness.com/deeptech/deep-tech-start-up-armatrix-raises-21mn-to-build-ai-native-snake-robots-for-industrial-use)
- *Job listings, November 2026:* robotics: US 4,618, India 7,283 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: robotics 2.3% → 4.5% and simulation 1.3% → 1.7% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).


**Job fit.** High for robotics simulation, sim-to-real and manipulation roles. Barrier: high (real robot cell, contact simulation and reinforcement learning).
