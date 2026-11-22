# Spacecraft systems projects: student guide

As of 2026-10-31

Each issue link is labeled **Direct** (part of the project work), **Related** (the same code or tool the project uses) or **Starter** (a first contribution to that codebase).

This guide contains six project specifications for teams of three students. Projects 1 and 2 are problem statements from HEX20 Labs (Technopark, Thiruvananthapuram); their problem text is reproduced exactly as HEX20 wrote it, and only the tools, timeline and benchmark sections are added. Projects 3–6 are new projects, designed against current job postings at SpaceX, HEX20's peers in India and other US space companies. All six projects run for 12 weeks. Five need only a laptop; project 5 adds low-cost hardware.

## The problem worth solving

Small-satellite companies now build and operate their own spacecraft, and they need engineers who can model, operate and automate them.

- **What HEX20 builds.** HEX20 builds 3U, 12U and 27U CubeSat buses and offers mission services from design to in-orbit operations. Its buses combine onboard computing with algorithms for attitude control and image processing, and support real-time neural networks ([satsearch](https://satsearch.co/suppliers/hex20)). Its first satellite, Nila, launched on a SpaceX rideshare in 2025, and its second, KOYO, launched on SpaceX Transporter-17 in July 2026 ([DT Next](https://www.dtnext.in/news/national/a-year-after-nila-keralas-hex20-reaches-space-again), [Channel IAM](https://en.channeliam.com/2026/07/13/hex20-spacex-transporter-17-spacecraft-launch/)). No HEX20 postings were public at the time of writing, so its relevance comes from its own problem statements and products.
- **What SpaceX hires for.** SpaceX's satellite teams list roles in collision avoidance, orbit determination, attitude control, power optimization, simulation and on-orbit operations software ([careers page](https://www.spacex.com/careers/)). Each project below cites the posting it matches.
- **What India hires for.** Digantara (space situational awareness), GalaxEye (onboard processing), Skyroot and Hansa Aerospace (guidance, navigation and control), and Pixxel (satellite operations) have current postings that match these projects. See "Demand in India" below.

## At a glance

| Project | Source | Duration | Difficulty | Hardware | Industry benchmark |
| --- | --- | --- | --- | --- | --- |
| 1. Communication link performance under tumbling | HEX20 | 12 weeks | Intermediate | Laptop | Cross-check with NASA GMAT; Ansys STK as reference |
| 2. Multi-payload power scheduling | HEX20 | 12 weeks | Intermediate | Laptop | Optimal schedule from a MILP or CP solver; Basilisk replay |
| 3. Conjunction assessment and collision-avoidance planning | New | 12 weeks | Advanced | Laptop | ESA Collision Avoidance Challenge dataset |
| 4. Telemetry anomaly detection for satellite operations | New | 12 weeks | Beginner to intermediate | Laptop | ESA Anomaly Detection Benchmark (ESA-ADB) |
| 5. Onboard AI for Earth observation on edge hardware | New | 12 weeks | Intermediate | Jetson Orin Nano | CloudSEN12 cloud detection; latency and energy per image |
| 6. Attitude determination with sensor fusion | New | 12 weeks | Intermediate | Laptop | Attitude error per sensor set, in sunlight and eclipse |

### Project 1 — Communication link performance under tumbling (from HEX20)

**12 weeks · laptop.**

**Difficulty:** Intermediate · **Skills to start:** Python, orbital mechanics basics, rotations and quaternions, RF link budgets.

**HEX20 problem statement** (HEX20/PS/COMM-TUMBLE/001, Rev A, 13 October 2026), reproduced without changes:

> **Background.** A satellite that loses attitude control, or is deliberately spun at a prescribed rate, presents a continuously changing antenna orientation relative to each ground station. Because antenna gain depends on the angle between the antenna boresight and the line of sight to the ground station, tumbling produces time-varying gain, link margin and visibility, even when the orbital geometry alone would permit a pass. Quantifying this effect is essential for assessing telemetry and command availability during anomalies, detumbling, and rate-controlled operations.
>
> **1 Objective.** To analyze the impact of satellite tumbling on the communication link performance between a satellite in a predefined orbit and multiple ground stations. The satellite may undergo random tumbling, and the study shall evaluate how this behavior affects the link with the ground segment during orbital motion.
>
> **2 Inputs.**
> - 2.1 Satellite Orbital Parameters: Orbital elements (semi-major axis, eccentricity, inclination, RAAN, argument of perigee, true anomaly) and epoch; Propagation duration and time step.
> - 2.2 Tumbling Rate / Angular Velocity: Angular velocity components about all three body axes (ωx, ωy, ωz); Initial attitude (and, for random tumbling, the statistical description of rates).
> - 2.3 Satellite Communication System Parameters: Transmit power, carrier frequency, modulation and coding scheme, data rate; Antenna type, gain pattern and mounting orientation (boresight vector in body frame); Losses (cable, polarization, pointing) and system noise temperature.
> - 2.4 Ground Station Locations and Parameters: Latitude, longitude and altitude of each ground station; Minimum elevation mask; Antenna gain, G/T, receiver sensitivity and required Eb/N0.
>
> **3 Outputs.** Orbital position details of the satellite over time; Orientation vector details (attitude and antenna boresight direction) over time; Graphical representation of communication status between the satellite and each ground station (visibility and link-closed / link-open timeline); Link parameters and performance analysis: link margin, C/N0, Eb/N0, and related metrics, including percentage of pass time with a closed link.
>
> **4 Generalized Methodology / Framework.** The work shall deliver a generalized methodology and framework that can be extended to: Different orbital configurations (altitude, inclination, eccentricity, constellations); Different communication system architectures (antenna types, frequency bands, link budgets); Controlled attitude operations at specified angular rates about different axes, in addition to random tumbling.
>
> **5 Analysis Summary.** For each time step t and ground station k, the link is evaluated from the geometry between the satellite antenna boresight and the line of sight to the station:
> (C/N0)k(t) = EIRP(θk(t)) − Lpath,k(t) − Lother + (G/T)k − 10 log10 kB
> Margink(t) = (Eb/N0)k(t) − (Eb/N0)req
> where θk(t) is the off-boresight angle determined by the orbital position, the tumbling-driven attitude and the station location. The link to station k is considered closed when the station is above its elevation mask and Margink(t) ≥ 0.

**Hardware and tools**

- A laptop
- Orbit propagation: [Orekit](https://www.orekit.org/), or [Skyfield](https://rhodesmill.org/skyfield/) and [sgp4](https://pypi.org/project/sgp4/) with orbit data from [CelesTrak](https://celestrak.org/NORAD/elements/)
- Attitude propagation for random and controlled rotation: [Basilisk](https://github.com/AVSLab/basilisk) or Orekit
- Atmospheric attenuation: [ITU-Rpy](https://github.com/inigodelportillo/ITU-Rpy), which implements the ITU-R propagation models
- Cross-checks: [NASA GMAT](https://github.com/nasa/GMAT) (free); [Ansys STK](https://www.ansys.com/products/missions/ansys-stk) is the commercial industry standard

**Timeline**

1. Weeks 1–2: propagate the orbit and compute visibility for several ground stations; check pass times against GMAT.
2. Weeks 3–4: propagate attitude for a fixed spin and for random tumbling; compute the antenna boresight in the station frame.
3. Weeks 5–6: build the link budget (EIRP from the gain pattern, path loss, atmospheric loss, G/T) and compute C/N0, Eb/N0 and margin at each time step.
4. Weeks 7–8: produce the visibility and link-closed timelines, and the percentage of each pass with a closed link.
5. Weeks 9–10: run Monte Carlo cases for random tumbling rates, and controlled spins about each axis.
6. Weeks 11–12: generalize the tool to other orbits, antennas and frequency bands; write up the results.

**Team.** One student owns orbit and visibility, one attitude and antenna geometry, and one the link budget and analysis. Each student spends about 12–15 hours a week.

**Deliverables.** An open-source tool, the outputs listed in section 3 of the problem statement, and a validation report against GMAT.

**Codebase and possible PRs.** a new open-source tool built on [Orekit](https://gitlab.orekit.org/orekit/orekit) and [ITU-Rpy](https://github.com/inigodelportillo/ITU-Rpy) · **Related:** [ITU-Rpy #115 refractivity temperature bug](https://github.com/inigodelportillo/ITU-Rpy/issues/115) · **Related:** [ITU-Rpy #109 missing P.618-14 update](https://github.com/inigodelportillo/ITU-Rpy/issues/109)

**Job fit.** Medium-high technical depth. It matches link-budget and mission-analysis roles. Barrier: medium (orbital mechanics and RF basics).

### Project 2 — Multi-payload power scheduling (from HEX20)

**12 weeks · laptop.**

**Difficulty:** Intermediate · **Skills to start:** Python, linear and integer optimization (MILP or CP), spacecraft power basics.

**HEX20 problem statement** (HEX20/PS/PWR-SCHED/001, Rev A, 28 August 2026), reproduced without changes:

> **Background.** Spacecraft with multiple payloads operating under limited onboard power must schedule payload activation intelligently across each orbit, day, and week to maximize mission utility while preserving power system health and margins. Manual or static scheduling approaches tend to be conservative, underutilizing available energy, or risk violating battery and power constraints during high-demand periods such as eclipse, peak loads, and degraded solar generation.
>
> **1 Objective.** To develop an optimized operational schedule for spacecraft payloads — determining when, how long, and in what sequence each payload should be operated per orbit, per day, and per week — such that mission data return (or payload utility) is maximized while all power, thermal, and operational constraints are respected throughout the spacecraft's operational lifetime, including end-of-life (EOL) degraded conditions.
>
> **2 Inputs.**
> - 2.1 Payload Characteristics: Nominal power consumption (per payload); Peak power consumption (per payload); Minimum continuous operation time required per activation cycle; Duty cycle limits / cooldown requirements (if any).
> - 2.2 Energy Storage (Battery): Battery pack capacity (Wh / Ah); Charge / discharge efficiency; Allowable state-of-charge (SoC) operating range (min–max); Battery degradation profile over mission life (if applicable).
> - 2.3 Energy Generation (Solar): Solar panel power generation as a function of orbital position / irradiance (sun-pointing, eclipse periods, angle of incidence); Panel conversion efficiency; End-of-life (EOL) degradation factor applied to generation capacity.
> - 2.4 Bus / Avionics Loads: Avionics nominal power consumption; Avionics peak power consumption; Power consumption profile per spacecraft operating mode (e.g., safe mode, nominal, payload-active, communication pass, ADCS maneuver).
> - 2.5 Orbital / Temporal Parameters: Orbit period, eclipse duration, sun-pointing geometry; Mission timeline granularity: per-orbit, daily, weekly horizons.
>
> **3 Constraints.**
> - Power Balance Constraint: Total instantaneous load (avionics + active payloads) must not exceed available power (solar generation + battery discharge capability) at any time.
> - Battery SoC Constraint: SoC must remain within the defined safe operating band at all times; net energy balance over each orbit (or defined period) must not deplete the battery below the allowable floor.
> - Peak Power Constraint: Combined peak power draw of simultaneously active loads must not exceed bus / battery peak discharge limits.
> - Operational Duration Constraint: Each payload, once activated, must run for at least its minimum required operation time; scheduling must avoid fragmenting operations below this threshold.
> - Duty Cycle Constraint: Payloads with duty-cycle or thermal cooldown limits must respect maximum on-time and minimum off-time between activations.
> - Mode Compatibility Constraint: Payload operation must be consistent with the spacecraft's current operating mode (e.g., no payload ops during safe mode or critical maneuvers).
> - Generation Variability Constraint: Schedule must remain feasible under worst-case (EOL-degraded, low-irradiance / eclipse-heavy) generation conditions, not just beginning-of-life nominal conditions.
> - Priority / Availability Constraint (optional, mission-specific): Higher-priority payloads or time-critical observations must be scheduled preferentially within feasible windows.
>
> **4 Problem Formulation (Summary).** Given the above inputs and constraints, determine the optimal payload activation schedule S(t) over a defined horizon (orbit / day / week) that maximizes a chosen objective function J (e.g., total payload operational time, data volume, or mission-weighted utility): max over S(t) of J(S(t)), subject to, for all t in the scheduling horizon:
> - Power balance: Pavionics(t) + Σi Pi(t)·Si(t) ≤ Pgen(t) + Pbatt,discharge(t)
> - SoC bounds: SoCmin ≤ SoC(t) ≤ SoCmax
> - Peak power: Σi Pi,peak(t)·Si(t) ≤ Pbus,peak
> - Min. operation time: if Si(t) = 1, duration ≥ Ti,min
> - Duty cycle: Ti,on ≤ Ti,on,max, Ti,off ≥ Ti,off,min
> - Mode compatibility: Si(t) = 0 if mode(t) ∉ Mi
>
> evaluated across both beginning-of-life (BOL) and end-of-life (EOL) power system performance, where Si(t) ∈ {0, 1} denotes the on/off activation state of payload i at time t.

**Hardware and tools**

- A laptop
- Power simulation: [Basilisk](https://github.com/AVSLab/basilisk) battery, solar-panel and power-load modules ([power modules](https://hanspeterschaub.info/basilisk/Documentation/simulation/power/_GeneralModuleFiles/index.html)); its [power demo](https://hanspeterschaub.info/basilisk/examples/scenarioPowerDemo.html) is a starting point
- Eclipse and sun geometry: Orekit or Skyfield
- Optimization: [Pyomo](https://www.pyomo.org/) for the model, with [OR-Tools CP-SAT](https://developers.google.com/optimization/cp/cp_solver) or [HiGHS](https://highs.dev/); [Gurobi](https://www.gurobi.com/academia/academic-program-and-licenses/) is free for academic use
- Reference planner: NASA JPL's [ASPEN](https://ai.jpl.nasa.gov/public/projects/aspen/)

**Timeline**

1. Weeks 1–2: model generation, eclipse and loads for one orbit in Basilisk; reproduce the power demo.
2. Weeks 3–4: write a static, rule-based schedule as the baseline.
3. Weeks 5–7: formulate the problem as a mixed-integer or constraint program, with every constraint in section 3 of the problem statement.
4. Weeks 8–9: solve for orbit, day and week horizons, at beginning of life and at end of life.
5. Week 10: replay every schedule in Basilisk and confirm that no constraint is violated.
6. Weeks 11–12: measure the gain over the baseline and the solve time per horizon; write up the results.

**Team.** One student owns the power model and simulation, one the optimization model, and one validation and analysis. Each student spends about 12–15 hours a week.

**Deliverables.** An open-source scheduler, schedules for each horizon at beginning and end of life, and a comparison with the static baseline.

**Codebase and possible PRs.** [Basilisk](https://github.com/AVSLab/basilisk), [bsk_rl](https://github.com/AVSLab/bsk_rl) · **Related:** [Basilisk #1602 extend the instrument controller](https://github.com/AVSLab/basilisk/issues/1602) · **Related:** [bsk_rl #358 use Basilisk's instrument controller](https://github.com/AVSLab/bsk_rl/issues/358)

**Job fit.** High technical depth for mission-planning and power-systems roles. Barrier: medium (optimization modeling).

**Research edge.** Research now trains reinforcement-learning schedulers and compares them with mixed-integer optimization ([Herrmann and Schaub, 2024](https://hanspeterschaub.info/PapersPrivate/Herrmann2024.pdf); [Frontiers in Space Technologies, 2023](https://www.frontiersin.org/journals/space-technologies/articles/10.3389/frspt.2023.1263489/full)). Basilisk's [bsk_rl](https://github.com/AVSLab/bsk_rl) provides environments for this. A team that finishes early can add a learned scheduler and compare it with its own optimum.

### Project 3 — Conjunction assessment and collision-avoidance planning (new)

**12 weeks · laptop.** Build a pipeline that screens a small constellation for close approaches, estimates collision probability, predicts how the risk will evolve, and plans the smallest avoidance maneuver.

**Difficulty:** Advanced · **Skills to start:** Python or Java (Orekit), orbital mechanics, probability and covariance.

**Why it is worth solving.** Low Earth orbit is crowded, and operators must decide quickly which close approaches need a maneuver. SpaceX's Starlink collision-avoidance team designs "autonomous on-satellite collision avoidance algorithms" and "fully automated maneuver scheduling decisions", and runs Monte Carlo analysis ([posting](https://boards.greenhouse.io/spacex/jobs/8923946002)). Its orbit-determination team supports collision avoidance and space safety ([posting](https://boards.greenhouse.io/spacex/jobs/8751036002)). In India, Digantara hires astrodynamics engineers for orbit determination and propagation in its space situational awareness platform ([posting](https://in.linkedin.com/jobs/view/4481950269)). ESA ran a machine-learning challenge to predict the final collision risk from a series of conjunction data messages (CDMs) ([Kelvins challenge](https://kelvins.esa.int/collision-avoidance-challenge/), [arXiv 2008.03069](https://arxiv.org/abs/2008.03069)). HEX20 operates its own satellites, so each new spacecraft adds conjunction screening to its operations.

**Hardware and tools**

- A laptop
- [Orekit](https://www.orekit.org/) for propagation and covariance; [CelesTrak SOCRATES](https://celestrak.org/SOCRATES/) for public conjunction reports; [Space-Track](https://www.space-track.org/documentation) for orbit data (free account)
- The ESA Collision Avoidance Challenge dataset; scikit-learn or PyTorch

**Timeline**

1. Weeks 1–2: propagate a set of public orbits and reproduce several SOCRATES close-approach reports.
2. Weeks 3–4: compute the probability of collision from position covariance for each event.
3. Weeks 5–7: train a model on the ESA dataset to predict the final risk from early CDMs, and compare it with the simple baseline of using the latest reported risk.
4. Weeks 8–9: plan the smallest maneuver that brings the risk below a threshold, with fuel and timing limits.
5. Weeks 10–11: run Monte Carlo cases with covariance errors to measure false alarms and missed events.
6. Week 12: write up the results.

**Team.** One student owns propagation and screening, one the risk model, and one maneuver planning and Monte Carlo. Each student spends about 12–15 hours a week.

**Deliverables.** An open-source screening and planning pipeline; the risk model's results on the ESA dataset compared with the latest-risk baseline; maneuver results with false-alarm and missed-event rates.

**Codebase and possible PRs.** a new open-source pipeline built on [Orekit](https://gitlab.orekit.org/orekit/orekit) · **Starter:** [open Orekit issues](https://gitlab.orekit.org/orekit/orekit/-/issues)

**Job fit.** High technical depth. It matches collision-avoidance, orbit-determination and space-safety roles. Barrier: medium (orbital mechanics and statistics).

### Project 4 — Telemetry anomaly detection for satellite operations (new)

**12 weeks · laptop.** Build an anomaly detector for satellite telemetry, score it on ESA's public benchmark, and give operators a triage tool that explains each alert.

**Difficulty:** Beginner to intermediate · **Skills to start:** Python, pandas, PyTorch, time-series ML basics.

**Why it is worth solving.** Operators of large fleets cannot watch every telemetry channel by hand. SpaceX's on-orbit operations software engineers build software "that automates fault detection, response, and operational workflows" and "enable[s] real-time anomaly triage" ([posting](https://boards.greenhouse.io/spacex/jobs/8706537002)). ESA released a benchmark of annotated real telemetry from its missions, and found that "new approaches are necessary to address operators' needs" ([ESA-ADB, arXiv 2406.17826](https://arxiv.org/abs/2406.17826), [code](https://github.com/kplabs-pl/ESA-ADB)). NASA JPL's Telemanom is the standard baseline ([arXiv 1802.04431](https://arxiv.org/abs/1802.04431), [code](https://github.com/khundman/telemanom)). HEX20 runs its own satellite control center, so the work applies to its operations.

**Hardware and tools**

- A laptop; one GPU or cloud time helps for the larger models
- [ESA-ADB](https://github.com/kplabs-pl/ESA-ADB), [Telemanom](https://github.com/khundman/telemanom), PyTorch
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) for the agentic version

**Timeline**

1. Weeks 1–2: run the ESA-ADB pipeline and reproduce its baseline results.
2. Weeks 3–5: build and tune a detector that uses relationships between channels.
3. Weeks 6–8: score it with ESA-ADB's metrics and compare it with the baselines.
4. Weeks 9–10: add an explanation for each alert, naming the channels and time window that caused it.
5. Weeks 11–12: test with a small group of operators or engineers on held-out anomalies; write up the results.

**Team.** One student owns data and evaluation, one the detector, and one the explanations and triage tool. Each student spends about 12–15 hours a week.

**Deliverables.** An open-source detector with ESA-ADB results, a triage tool, and a user study.

**Codebase and possible PRs.** [ESA-ADB](https://github.com/kplabs-pl/ESA-ADB), [Telemanom](https://github.com/khundman/telemanom) · **Direct:** [ESA-ADB #36 iForest baseline cannot run](https://github.com/kplabs-pl/ESA-ADB/issues/36) · **Starter:** [Telemanom #89 plotting error](https://github.com/khundman/telemanom/issues/89)

**Agentic version (MCP, Python).** An AI agent reads alerts through Model Context Protocol (MCP) tools for telemetry, alert history and procedures, and drafts a triage note for the operator. Score it on held-out labeled anomalies.

**Job fit.** High technical depth. It matches satellite-operations software and machine-learning roles. Barrier: low to medium; it is the easiest starting point among the new projects.

### Project 5 — Onboard AI for Earth observation on edge hardware (new)

**12 weeks · Jetson Orin Nano.** Train a cloud-detection model, compress it, and run it on a small embedded computer, measuring accuracy, latency and energy per image as if it were running on a satellite.

**Difficulty:** Intermediate · **Skills to start:** Python, PyTorch and CNNs, C++ or Rust, Linux, quantization basics.

**Why it is worth solving.** Satellites collect more images than they can send to the ground, so filtering on board saves downlink time. ESA's Φ-Sat-1 (2020) ran a neural network on board to discard cloudy images ([Ubotica](https://www.ubotica.com/news/successful-launch-of-ground-breaking-ai-enabled-earth-observation-satellite)). GalaxEye's Space Edge Computing Engineer builds "onboard satellite processing pipelines that run on resource-constrained space-grade computing platforms", using C++, Python and Rust, with ONNX Runtime and TensorRT preferred ([posting](https://in.linkedin.com/jobs/view/4481647673)). SpaceX hires software engineers for its AI satellites ([posting](https://boards.greenhouse.io/spacex/jobs/8676015002)). HEX20's buses support real-time neural networks on board ([satsearch](https://satsearch.co/suppliers/hex20)).

**Hardware and tools**

- An [NVIDIA Jetson Orin Nano Super developer kit](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/nano-super-developer-kit/), and a GPU or cloud time for training
- [CloudSEN12](https://cloudsen12.github.io/), an expert-labeled cloud and cloud-shadow dataset for Sentinel-2
- PyTorch, ONNX Runtime, TensorRT; C++ or Rust for the inference pipeline

**Timeline**

1. Weeks 1–2: load CloudSEN12 and train a baseline segmentation model.
2. Weeks 3–5: shrink the model with quantization and pruning, tracking accuracy.
3. Weeks 6–8: deploy it on the Jetson with TensorRT in a C++ or Rust pipeline.
4. Weeks 9–10: measure accuracy, latency and energy per image at several power modes.
5. Weeks 11–12: estimate the downlink saved for a sample orbit; write up the results.

**Team.** One student owns training, one compression, and one the embedded pipeline and measurements. Each student spends about 12–15 hours a week.

**Deliverables.** An open-source onboard pipeline; accuracy on CloudSEN12; latency and energy per image; an estimate of downlink saved.

**Codebase and possible PRs.** a new open-source onboard pipeline; no upstream project is targeted.

**Job fit.** High technical depth. It matches edge-AI and onboard-processing roles. Barrier: medium.

### Project 6 — Attitude determination with sensor fusion (new)

**12 weeks · laptop.** Estimate a small satellite's attitude by fusing coarse and fine sun sensors, a magnetometer, a gyro (IMU), GNSS and optionally a star tracker in an extended Kalman filter, and measure how accuracy changes with each sensor set and in eclipse. Optional extension: coarse attitude control with magnetorquers.

**Difficulty:** Intermediate · **Skills to start:** Python, linear algebra, rotations and quaternions, Kalman filter basics.

**Why it is worth solving.** A satellite can point its antenna, panels and payload only as well as it knows its attitude, and this links directly to project 1. Small satellites carry exactly these sensors, and the standard method is to fuse gyro propagation with sun, magnetic-field and star measurements in a multiplicative extended Kalman filter ([Markley and Crassidis, *Fundamentals of Spacecraft Attitude Determination and Control*](https://link.springer.com/book/10.1007/978-1-4939-0802-8)). SpaceX's Starlink attitude control engineers run "Monte Carlo simulation analysis" ([posting](https://boards.greenhouse.io/spacex/jobs/8755408002)), Skyroot's GNC engineers design attitude determination algorithms ([posting](https://in.linkedin.com/jobs/view/4474609643)), and HEX20's buses run attitude-control algorithms ([satsearch](https://satsearch.co/suppliers/hex20)).

**Hardware and tools**

- A laptop
- [Basilisk](https://github.com/AVSLab/basilisk) for the orbit, attitude and [sensor models](https://github.com/AVSLab/basilisk/tree/develop/src/simulation/sensors): coarse sun sensors, magnetometer, IMU and star tracker, with the [World Magnetic Model](https://github.com/AVSLab/basilisk/tree/develop/src/simulation/environment/magneticFieldWMM). Basilisk has no fine sun sensor or GNSS model, so model them as truth plus noise.
- Basilisk's [inertial UKF](https://github.com/AVSLab/basilisk/tree/develop/src/fswAlgorithms/attDetermination/InertialUKF) as a reference filter
- Python and NumPy

**Timeline**

1. Weeks 1–2: set up a CubeSat in low Earth orbit in Basilisk with truth attitude; add the sensor models, plus fine sun sensor and GNSS as truth plus noise.
2. Weeks 3–4: compute attitude from two vectors (TRIAD) and from many (QUEST); report accuracy for each sensor pair.
3. Weeks 5–7: write a multiplicative EKF that propagates with the gyro and updates with sun, magnetic-field and star-tracker measurements; GNSS position gives the reference field and sun direction. Estimate gyro bias.
4. Weeks 8–9: run Monte Carlo cases over noise, bias and initial error; compare sensor sets (coarse sun sensors and magnetometer; fine sun sensor and magnetometer; with and without star tracker), in sunlight and eclipse.
5. Weeks 10–11: compare with Basilisk's inertial UKF; test a failed sensor.
6. Week 12: release the estimator and report.

Optional extension, in place of weeks 10–11: coarse control with magnetorquers. Write B-dot detumbling with Basilisk's [magnetorquer model](https://github.com/AVSLab/basilisk/tree/develop/src/simulation/dynamics/MtbEffector), and measure detumble time over Monte Carlo cases.

**Team.** One student owns the simulation and sensor models, one the estimators, and one Monte Carlo evaluation. Each student spends about 12–15 hours a week.

**Deliverables.** An open-source attitude estimator; attitude error for each sensor set, in sunlight and eclipse; a comparison with Basilisk's filter; detumble time, if the extension is done.

**Codebase and possible PRs.** [Basilisk](https://github.com/AVSLab/basilisk) · **Direct:** contribute a fine sun sensor or GNSS receiver model, which Basilisk lacks (no open issue yet; discuss with the maintainers first).

**Job fit.** High. It matches GNC and attitude determination and control (ADCS) roles at SpaceX, Skyroot and HEX20. Barrier: medium (estimation theory and quaternions).

## Demand in India

- **HEX20 (Thiruvananthapuram):** HEX20 builds and operates small satellites from Technopark. Projects 1 and 2 are its own problems, and projects 4–6 match its stated capabilities.
- **Bengaluru:** Digantara ([astrodynamics](https://in.linkedin.com/jobs/view/4481950269), [mission design](https://in.linkedin.com/jobs/view/4477121650)), GalaxEye ([edge computing](https://in.linkedin.com/jobs/view/4481647673)), Pixxel ([spacecraft controller](https://in.linkedin.com/jobs/view/4466754262)), ReOrbit ([payload](https://in.linkedin.com/jobs/view/4482529586), [power systems](https://in.linkedin.com/jobs/view/4482535435)) and Hansa Aerospace ([GNC](https://in.linkedin.com/jobs/view/4469463176)).
- **Hyderabad and Gurugram:** Skyroot ([GNC](https://in.linkedin.com/jobs/view/4474609643)), AST SpaceMobile ([flight software](https://in.linkedin.com/jobs/view/4468207419)) and Samtel Avionics ([systems engineering](https://in.linkedin.com/jobs/view/4475418110)).

## Demand in the US

- **SpaceX:** [collision avoidance](https://boards.greenhouse.io/spacex/jobs/8923946002), [orbit determination](https://boards.greenhouse.io/spacex/jobs/8751036002), [attitude control](https://boards.greenhouse.io/spacex/jobs/8755408002), [satellite power systems](https://boards.greenhouse.io/spacex/jobs/8459660002), [power optimization](https://boards.greenhouse.io/spacex/jobs/8647459002), [on-orbit operations software](https://boards.greenhouse.io/spacex/jobs/8706537002), [C++ simulation](https://boards.greenhouse.io/spacex/jobs/8682197002) and [AI satellites](https://boards.greenhouse.io/spacex/jobs/8676015002).
- **Other companies:** Planet ([mission optimization](https://in.linkedin.com/jobs/view/4473919240)), BlackSky ([mission planning](https://in.linkedin.com/jobs/view/4477479221)), AST SpaceMobile ([RF](https://in.linkedin.com/jobs/view/4484489748)), ThinKom ([SATCOM](https://in.linkedin.com/jobs/view/4481818436)), Quantum Space ([astrodynamics](https://in.linkedin.com/jobs/view/4468234296)), Portal Space Systems ([power](https://in.linkedin.com/jobs/view/4450751530)) and True Anomaly ([power](https://in.linkedin.com/jobs/view/4479200227)).

## How hiring managers will judge your project

| Project | What it shows | Judge it by |
| --- | --- | --- |
| 1. Link under tumbling | Mission and link analysis | Agreement with GMAT; closed-link percentage per pass |
| 2. Power scheduling | Optimization under real constraints | Gain over the static baseline; zero violations at end of life |
| 3. Collision avoidance | Space-safety decision making | ESA dataset results; false-alarm and missed-event rates |
| 4. Telemetry anomalies | Operations automation | ESA-ADB scores compared with baselines |
| 5. Onboard AI | Edge deployment | Accuracy, latency and energy per image |
| 6. Attitude determination | GNC and ADCS | Monte Carlo attitude error per sensor set |

- **Bring:** a public repository, results with the exact command to reproduce them, and a short write-up of what did not work.
- **For HEX20 projects:** present the results against the outputs listed in HEX20's problem statement.

## Sources

Every link below was opened and checked on 2026-10-31, and each arXiv ID was matched to its paper title. Issues and pull requests are linked in each project's codebase section. SpaceX postings were read through SpaceX's public Greenhouse job board.

**HEX20**

- [HEX20 on satsearch](https://satsearch.co/suppliers/hex20) · [DT Next on HEX20's second satellite](https://www.dtnext.in/news/national/a-year-after-nila-keralas-hex20-reaches-space-again) · [Channel IAM on the Transporter-17 launch](https://en.channeliam.com/2026/07/13/hex20-spacex-transporter-17-spacecraft-launch/)

**Postings**

- SpaceX: [careers](https://www.spacex.com/careers/) · [collision avoidance](https://boards.greenhouse.io/spacex/jobs/8923946002) · [orbit determination](https://boards.greenhouse.io/spacex/jobs/8751036002) · [attitude control](https://boards.greenhouse.io/spacex/jobs/8755408002) · [satellite power systems](https://boards.greenhouse.io/spacex/jobs/8459660002) · [power optimization](https://boards.greenhouse.io/spacex/jobs/8647459002) · [on-orbit operations software](https://boards.greenhouse.io/spacex/jobs/8706537002) · [C++ simulation](https://boards.greenhouse.io/spacex/jobs/8682197002) · [AI satellites](https://boards.greenhouse.io/spacex/jobs/8676015002)
- Other US: [Planet](https://in.linkedin.com/jobs/view/4473919240) · [BlackSky](https://in.linkedin.com/jobs/view/4477479221) · [AST SpaceMobile](https://in.linkedin.com/jobs/view/4484489748) · [ThinKom](https://in.linkedin.com/jobs/view/4481818436) · [Quantum Space](https://in.linkedin.com/jobs/view/4468234296) · [Portal Space Systems](https://in.linkedin.com/jobs/view/4450751530) · [True Anomaly](https://in.linkedin.com/jobs/view/4479200227)
- India: [Digantara astrodynamics](https://in.linkedin.com/jobs/view/4481950269) · [Digantara mission design](https://in.linkedin.com/jobs/view/4477121650) · [GalaxEye edge computing](https://in.linkedin.com/jobs/view/4481647673) · [Pixxel](https://in.linkedin.com/jobs/view/4466754262) · [ReOrbit payload](https://in.linkedin.com/jobs/view/4482529586) · [ReOrbit power](https://in.linkedin.com/jobs/view/4482535435) · [Hansa Aerospace](https://in.linkedin.com/jobs/view/4469463176) · [Skyroot](https://in.linkedin.com/jobs/view/4474609643) · [AST SpaceMobile, Hyderabad](https://in.linkedin.com/jobs/view/4468207419) · [Samtel Avionics](https://in.linkedin.com/jobs/view/4475418110)

**Benchmarks, data and research**

- [ESA Collision Avoidance Challenge](https://kelvins.esa.int/collision-avoidance-challenge/) · [arXiv 2008.03069](https://arxiv.org/abs/2008.03069) · [ESA-ADB](https://github.com/kplabs-pl/ESA-ADB) · [arXiv 2406.17826](https://arxiv.org/abs/2406.17826) · [Telemanom](https://github.com/khundman/telemanom) · [arXiv 1802.04431](https://arxiv.org/abs/1802.04431) · [CloudSEN12](https://cloudsen12.github.io/)
- [Herrmann and Schaub, 2024](https://hanspeterschaub.info/PapersPrivate/Herrmann2024.pdf) · [Frontiers in Space Technologies, 2023](https://www.frontiersin.org/journals/space-technologies/articles/10.3389/frspt.2023.1263489/full) · [Ubotica on Φ-Sat-1](https://www.ubotica.com/news/successful-launch-of-ground-breaking-ai-enabled-earth-observation-satellite)

**Tools**

- Orbit and links: [Orekit](https://www.orekit.org/) · [Skyfield](https://rhodesmill.org/skyfield/) · [sgp4](https://pypi.org/project/sgp4/) · [CelesTrak](https://celestrak.org/NORAD/elements/) · [CelesTrak SOCRATES](https://celestrak.org/SOCRATES/) · [Space-Track](https://www.space-track.org/documentation) · [ITU-Rpy](https://github.com/inigodelportillo/ITU-Rpy) · [NASA GMAT](https://github.com/nasa/GMAT) · [Ansys STK](https://www.ansys.com/products/missions/ansys-stk)
- Simulation and scheduling: [Basilisk](https://github.com/AVSLab/basilisk) · [Basilisk power modules](https://hanspeterschaub.info/basilisk/Documentation/simulation/power/_GeneralModuleFiles/index.html) · [Basilisk power demo](https://hanspeterschaub.info/basilisk/examples/scenarioPowerDemo.html) · [bsk_rl](https://github.com/AVSLab/bsk_rl) · [Pyomo](https://www.pyomo.org/) · [OR-Tools CP-SAT](https://developers.google.com/optimization/cp/cp_solver) · [HiGHS](https://highs.dev/) · [Gurobi academic licenses](https://www.gurobi.com/academia/academic-program-and-licenses/) · [JPL ASPEN](https://ai.jpl.nasa.gov/public/projects/aspen/)
- Attitude determination: [Basilisk sensor models](https://github.com/AVSLab/basilisk/tree/develop/src/simulation/sensors) · [Basilisk inertial UKF](https://github.com/AVSLab/basilisk/tree/develop/src/fswAlgorithms/attDetermination/InertialUKF) · [Basilisk magnetorquer model](https://github.com/AVSLab/basilisk/tree/develop/src/simulation/dynamics/MtbEffector) · [Markley and Crassidis textbook](https://link.springer.com/book/10.1007/978-1-4939-0802-8)
- Hardware: [NVIDIA Jetson Orin Nano Super](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/nano-super-developer-kit/) · [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
