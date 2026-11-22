# Attitude determination with sensor fusion: a multiplicative EKF for a small satellite

**12 weeks · laptop.** A satellite can point its antenna, solar panels and payload only as well as it knows its own orientation (attitude). Small satellites estimate attitude by fusing a gyro with sun sensors, a magnetometer and, on better buses, a star tracker. Build that estimator, a multiplicative extended Kalman filter, in a high-fidelity open-source spacecraft simulator. Then measure how attitude error changes with each sensor set, in sunlight and in eclipse, and when a sensor fails. Two tracks: an open-source track in Basilisk and a self-contained track that needs no upstream merge.

**Difficulty: Intermediate**

**Skills to start:** Python, linear algebra, rotations and quaternions, Kalman filter basics, some C or C++ for reading simulator modules.

**Why it is worth solving.** The standard method across the industry is to propagate attitude with the gyro and correct it with vector measurements and star-tracker quaternions in a multiplicative EKF that also estimates gyro bias ([Markley and Crassidis, *Fundamentals of Spacecraft Attitude Determination and Control*](https://link.springer.com/book/10.1007/978-1-4939-0802-8)). Sensor choice sets what a mission can do. NASA's survey of small-spacecraft hardware lists coarse sun sensors at ±1–3° (3σ), fine sun sensors at ±0.01–0.05°, star trackers at a few arcseconds, and integrated attitude units from 0.002° to 5° ([NASA State of the Art of Small Spacecraft Technology, GNC](https://www.nasa.gov/smallsat-institute/sst-soa/guidance-navigation-and-control/)). The same estimator design runs in drones: PX4's EKF2 fuses gyro, magnetometer and GNSS in a quaternion error-state filter ([EKF2 guide](https://docs.px4.io/main/en/advanced_config/tuning_the_ecl_ekf.html)). The hard parts are a filter that stays consistent when only a magnetometer is available in eclipse, handling gyro bias and a failed sensor, and an honest Monte Carlo evaluation. AI angle (optional): compare the MEKF with KalmanNet, a filter whose Kalman gain is learned by a recurrent network for partly known dynamics ([arXiv 2107.10043](https://arxiv.org/abs/2107.10043)), under deliberate model mismatch.

**What students learn (technical)**

- Attitude representations: direction cosine matrices, quaternions and modified Rodrigues parameters, and their singularities
- Static attitude determination from vector pairs and sets: TRIAD and QUEST, and their error covariance
- The multiplicative EKF: gyro propagation, error-state quaternion updates, gyro-bias estimation and filter consistency checks (NEES, NIS)
- Sensor models: coarse sun sensors, magnetometer with the [World Magnetic Model](https://github.com/AVSLab/basilisk/tree/develop/src/simulation/environment/magneticFieldWMM), IMU and star tracker, all available as [Basilisk sensor modules](https://github.com/AVSLab/basilisk/tree/develop/src/simulation/sensors)
- Observability: why magnetometer-only attitude is weak, and what eclipse removes
- Monte Carlo evaluation over noise, bias and initial error, and fault detection for a failed sensor
- Optional: B-dot detumbling with a [magnetorquer model](https://github.com/AVSLab/basilisk/tree/develop/src/simulation/dynamics/MtbEffector)

**Track A: open source (Basilisk, with PX4 EKF2 as a second target)**

- *Work area, not a fixed issue list.* Basilisk, the spacecraft simulation framework from the University of Colorado's AVS Lab, is growing. Issues and pull requests not written by bots went from 115 (May–Jul 2026) to 158 (Aug–Oct), and issues alone from 32 to 51, with 65 more items in November 1–21. New issues arrived at 6, 14 and 31 a month in Aug–Oct and 40 so far in November. 30 pull requests from 12 authors outside the project's 15 most frequent contributors were merged in Aug–Oct. Open issues are few, because maintainers close them quickly: on 2026-11-21, 13 of 18 had no assignee, and about six of those had no linked open pull request. Pull requests go against `develop`, each tied to an issue ticket. They need at least one approving review, a rebase onto `develop`, and are merged with a merge commit ([CONTRIBUTING](https://github.com/AVSLab/basilisk/blob/develop/CONTRIBUTING.md)). AI tools may be used, but AI must not appear as an author in commit metadata. A second upstream target is PX4's EKF2 estimator: estimator-related PX4 issues and pull requests went from 122 to 227 over the same periods ([contributing](https://docs.px4.io/main/en/contribute/)). Pick and announce issues in week 1, and check each thread for earlier volunteers.
- *Example open, unassigned issues (2026-11-21):* [Basilisk #1726 shortest-grid-path mode for constrainedAttitudeManeuver](https://github.com/AVSLab/basilisk/issues/1726) · [Basilisk #1717 pixelLineConverter puts the image centre half a pixel off for odd resolutions](https://github.com/AVSLab/basilisk/issues/1717) · [Basilisk #1718 spacecraftReconfig starts each burn late](https://github.com/AVSLab/basilisk/issues/1718) · [Basilisk #1684 stochastic integrator evaluates the first step at a negative time](https://github.com/AVSLab/basilisk/issues/1684) · [PX4 #28837 RFC: scale EKF2 GNSS measurement noise by error correlation time](https://github.com/PX4/PX4-Autopilot/issues/28837)
- *Work:* fix two issues with regression tests. Then contribute a sensor model Basilisk lacks: a fine sun sensor or a GNSS receiver. Open a ticket and agree the interface with maintainers first. #1726 was filed by the lab lead, so ask on the issue before starting it.
- *Deliverables:* merged pull requests with tests; the new sensor model with a unit test and an example scenario.

**Track B: self-contained**

- Set up a CubeSat in low Earth orbit in Basilisk with truth attitude and its sensor models; model a fine sun sensor and GNSS as truth plus noise.
- Implement TRIAD and QUEST, then a multiplicative EKF that propagates with the gyro, updates with sun, magnetic-field and star-tracker measurements, and estimates gyro bias. GNSS position supplies the reference field and sun direction.
- Run Monte Carlo cases comparing sensor sets in sunlight and eclipse: coarse sun sensors with magnetometer, fine sun sensor with magnetometer, and each with and without a star tracker. Test a failed sensor.
- Compare against Basilisk's [inertial UKF](https://github.com/AVSLab/basilisk/tree/develop/src/fswAlgorithms/attDetermination/InertialUKF) and, optionally, a KalmanNet-style learned filter.
- *Deliverables:* the open-source estimator with tests; attitude and bias error per sensor set, in sunlight and eclipse; the comparison with the reference filters.

**Timeline**

1. Weeks 1–2: build the Basilisk scenario and sensor models; pick issues (Track A).
2. Weeks 3–4: TRIAD and QUEST with accuracy per sensor pair; reproduce chosen issues with tests (Track A).
3. Weeks 5–7: write the multiplicative EKF with bias estimation; fix issues (Track A).
4. Weeks 8–9: Monte Carlo runs over sensor sets, sunlight and eclipse; start the sensor-model contribution (Track A).
5. Weeks 10–11: compare with the inertial UKF, test a failed sensor, optional learned filter or B-dot detumbling.
6. Week 12: release the estimator and report.

**Industry benchmark.** The pointing-knowledge figures in NASA's [State of the Art of Small Spacecraft Technology, GNC chapter](https://www.nasa.gov/smallsat-institute/sst-soa/guidance-navigation-and-control/): ±1–3° for coarse sun sensors, ±0.01–0.05° for fine sun sensors, a few arcseconds for star trackers, and 0.002–5° for integrated attitude units. Report the estimator's 3σ attitude error for each sensor set against the class of hardware it represents, and against Basilisk's inertial UKF on the same Monte Carlo seeds. Check consistency with NEES and NIS.

**Team.** One student owns the simulation and sensor models (plus the sensor-model contribution), one the estimators, and one Monte Carlo evaluation and the Track A fixes. About 12–15 hours a week each.

**Who's hiring**

- *US:* [SpaceX](https://job-boards.greenhouse.io/spacex/jobs/8722945002), [Muon Space](https://job-boards.greenhouse.io/muonspace/jobs/5261445007)
- *India:* [AST SpaceMobile](https://job-boards.greenhouse.io/astspacemobile/jobs/4704625005)
- *Indian startups in this area:* [Dhruva Space](https://inc42.com/buzz/dhruva-space-bags-%e2%82%b9105-cr-under-rdi-fund-for-satellite-platform/), [Digantara](https://india.entrepreneur.com/news-and-trends/reliance-leads-usd-50-mn-investment-in-spacetech-firm/502349)
- *Job listings, November 2026:* satellite: US 3,295, India 13,219 (US from Dice, India from Naukri); robotics: US 4,618, India 7,283 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: satellites and aerospace 1.8% → 2.4% and robotics 2.3% → 4.5% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for GNC and attitude determination and control (ADCS) roles, and for state-estimation roles in drones and robotics. Barrier: medium (estimation theory and quaternions).
