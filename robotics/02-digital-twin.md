# Digital twin of a robot cell: one ROS 2 stack for simulation and the real arm, and the measured gap

**12 weeks · robot cell.** A digital twin is a simulation of a real robot cell close enough to the real thing that you can test motions, perception and whole task runs on it before running them on the robot. It is only useful if you know how far it is from reality. Build a twin of a robot arm, a depth camera and NIST Task Board 1. Drive the twin and the real arm from the same ROS 2 stack, model the camera's noise, and measure where the twin and the cell differ in pose, depth, motion and task score. Two tracks: an open-source track in MoveIt 2 and a self-contained track that needs no upstream merge.

**Difficulty: Intermediate**

**Skills to start:** Python, some C++, Linux, ROS 2 basics, linear algebra for 3D transforms; CUDA helps.

**Why it is worth solving.** Robot software is built so that the same controllers and configuration run against a simulator or the real robot, which is what makes a twin practical. Isaac Sim hosts a ros2_control controller manager inside the simulator and presents the simulated robot as a hardware interface ([ROS 2 Control](https://docs.isaacsim.omniverse.nvidia.com/latest/ros2_tutorials/robot_control/tutorial_ros2_control.html)), and MuJoCo has a ros2_control package with RGB-D camera plugins ([mujoco_ros2_control](https://github.com/ros-controls/mujoco_ros2_control)). Arm vendors' ROS 2 drivers support the same swap: the Universal Robots driver runs against ros2_control's mock hardware or the URSim simulator ([simulation](https://github.com/UniversalRobots/Universal_Robots_ROS2_Driver/blob/main/ur_robot_driver/doc/usage/simulation.rst)), and Franka's runs with `use_fake_hardware` ([franka_ros2](https://github.com/frankarobotics/franka_ros2)). Swapping the backend is the easy part. The hard part is knowing how far the twin is from the real cell. Calibration error, depth noise, collision geometry, and the gap between the trajectory that was planned and the one that was executed all add up. NIST's assembly benchmarks ask for repeated trials with confidence intervals for exactly this reason ([protocol](https://www.nist.gov/document/protocolnistassemblytaskboardsv10)).

**What students learn (technical)**

- Robot and scene description formats ([URDF](https://docs.ros.org/en/rolling/Tutorials/Intermediate/URDF/URDF-Main.html), [MJCF](https://mujoco.readthedocs.io/en/stable/modeling.html), [USD](https://openusd.org/release/index.html)), and turning CAD into collision meshes by convex decomposition ([CoACD](https://github.com/SarahWeiii/CoACD))
- Hardware abstraction in [ros2_control](https://control.ros.org/rolling/index.html): one controller configuration running against [mock hardware](https://control.ros.org/rolling/doc/ros2_control/hardware_interface/doc/mock_components_userdoc.html), a simulator and the real arm
- Camera intrinsics and hand-eye calibration (solving for the camera-to-robot transform) ([easy_handeye2](https://github.com/marcoesposito1988/easy_handeye2))
- Depth-camera noise models fitted to real frames, and comparing simulated with real images on held-out views
- Point-cloud registration with iterative closest point (ICP) ([Open3D tutorial](https://www.open3d.org/docs/release/tutorial/pipelines/icp_registration.html)) and running it on the GPU
- Motion planning and time parameterization under joint velocity and acceleration limits ([MoveIt time parameterization](https://moveit.picknik.ai/main/doc/examples/time_parameterization/time_parameterization_tutorial.html)), and comparing commanded with measured motion
- Experimental design for comparing simulation with reality: matched trial conditions, repeated trials, confidence intervals

**Hardware and tools**

- Arm: Universal Robots UR3e or UR5e, or Franka Research 3, with a parallel gripper ([MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie) has UR5e, FR3 and Robotiq 2F-85 models to start from)
- Camera: Intel RealSense D405 or D435 ([librealsense](https://github.com/IntelRealSense/librealsense))
- A laser-cut [NIST Task Board 1](https://www.nist.gov/el/intelligent-systems-division-73500/robotic-grasping-and-manipulation-assembly/assembly)
- GPU: for an Isaac Sim twin, a GeForce RTX 4080 16 GB or better (the [Isaac Sim minimum](https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html); the README's Hardware and tools section covers cheaper 16 GB cards) or a cloud L4 or A10. For a MuJoCo twin, any GeForce RTX (20-series or newer) with 8 GB of VRAM, laptop GPUs included.
- Software: [ros2_control](https://github.com/ros-controls/ros2_control), [MoveIt 2](https://github.com/moveit/moveit2), [easy_handeye2](https://github.com/marcoesposito1988/easy_handeye2), [CoACD](https://github.com/SarahWeiii/CoACD), and [cuRobo](https://github.com/NVlabs/curobo). cuRobo v2 shipped in v0.8.0 (April 2026) with a changed API, and v0.9.0 (November 2026) is its faster release ([releases](https://github.com/NVlabs/curobo/releases)). Use v2 from the start.

**Track A: open source (MoveIt 2)**

- *Work area, not a fixed issue list.* MoveIt 2 is growing. Issues and pull requests not written by bots went from 82 (May–Jul 2026) to 116 (Aug–Oct), and issues alone from 30 to 38. 250 open issues had no assignee on 2026-11-21. Outside contributions are merged: 34 pull requests from 17 authors were merged in Aug–Oct ([contributing](https://moveit.ai/documentation/contributing/)). These issues are examples. Pick and announce yours in week 1.
- *Example open, unassigned issues (2026-11-21):* [#3778 time parameterization commands accelerations above the declared joint limit](https://github.com/moveit/moveit2/issues/3778) · [#3779 max_acceleration_scaling_factor not honored](https://github.com/moveit/moveit2/issues/3779) · [#3849 a planned trajectory may not meet its limits by the time it reaches the controller](https://github.com/moveit/moveit2/issues/3849) · [#3802 move_group memory grows with attached mesh objects in a long-running pick-and-place cell](https://github.com/moveit/moveit2/issues/3802) · [#3785 no supported way to visualize a programmatically modified robot model](https://github.com/moveit/moveit2/issues/3785)
- *Work:* reproduce two or three issues on the twin, fix them with tests, and confirm each fix on the real arm. For limit issues such as #3778 and #3779, log commanded against declared limits, and on the real arm against measured joint motion, before and after the fix.
- *Deliverables:* merged fixes with tests; before-and-after measurements on the twin and the real arm.

**Track B: self-contained**

- Build the twin of the arm, camera and Task Board 1 in Isaac Sim or MuJoCo, from CAD to collision meshes to URDF, MJCF or USD. One launch argument should switch the same ros2_control and MoveIt configuration between mock hardware, the simulator and the real arm. Add cuRobo planning.
- Calibrate camera intrinsics and the hand-eye transform, and fit a depth-noise model to real frames. Write a CUDA kernel that turns depth images into point clouds and a GPU ICP that measures the board's pose error between the twin and the real cell. Compare their speed with a CPU version.
- Run matched trials in simulation and on the robot across board placement offsets, lighting changes and an obstruction. Measure success, placement accuracy and cycle time.
- *Deliverables:* the twin pipeline as scripts; a report on the gap in pose, depth error, trajectory tracking and Task Board 1 score; the speedup of GPU point clouds and ICP over the CPU version.

**Timeline**

1. Weeks 1–2: set up the cell, its safety systems and ROS 2. Bring up the arm on mock hardware and then for real with the same controllers. Pick issues (Track A).
2. Weeks 3–4: convert CAD to collision meshes and then to URDF, MJCF and USD. Calibrate the camera intrinsics and the hand-eye transform.
3. Weeks 5–6: make one launch setup drive both the twin and the robot. Add planning, then reproduce the chosen issues on the twin (Track A) or fit the depth-noise models (Track B).
4. Weeks 7–9: fix the issues with tests and check them on the real arm (Track A), or build GPU point clouds and ICP and measure pose and depth error on held-out views (Track B).
5. Weeks 10–11: run matched trials in simulation and on the robot, and score Task Board 1 in both.
6. Week 12: produce an overlay video and gap plots, write up, and release the code.

**Industry benchmark.** The [NIST Task Board 1 benchmark](https://www.nist.gov/document/benchmarknistassemblytaskboard1v10): each part scores points for being inserted or threaded, seated and placed (120 points in total for assembly, 60 for disassembly). Results are reported over 32 trials as mean, standard deviation and 95% confidence interval of completion time and percent completed ([NIST task boards](https://www.nist.gov/el/intelligent-systems-division-73500/robotic-grasping-and-manipulation-assembly/assembly), [Frontiers 2022](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2022.999348/full)). Score the 15 peg, gear and nut items (90 assembly points) under the same protocol in the twin and on the real cell. The difference between the two is the headline sim-to-real gap.

**Team.** One student owns the assets and the twin, one ROS 2, calibration and sensors (or the MoveIt fixes), and one the trials and analysis. About 12–15 hours a week each, plus scheduled lab sessions.

**Who's hiring**

- *US:* [Agility Robotics](https://job-boards.greenhouse.io/agilityrobotics/jobs/6242659004), [Apptronik](https://job-boards.greenhouse.io/apptronik/jobs/6230951004), [Path Robotics](https://job-boards.greenhouse.io/pathrobotics/jobs/8627330002)
- *India:* [NVIDIA](https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite/job/India-Bengaluru/Senior-Software-Engineer---Applied-Research-in-Robotics_JR2021411)
- *Indian startups in this area:* [CynLr](https://jobs.ashbyhq.com/cynlr/376f9df8-a77e-45f1-bf5c-1647506074a1)
- *Job listings, November 2026:* robotics: US 4,618, India 7,283 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: robotics 2.3% → 4.5% and CUDA and GPU 1.8% → 2.7% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).


**Job fit.** High for robotics simulation, ROS 2 integration and perception roles. Barrier: medium (it needs access to a real cell and lab safety training).
