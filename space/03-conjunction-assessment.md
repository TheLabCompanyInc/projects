# Conjunction assessment and collision-avoidance planning

**12 weeks · laptop.** Satellite operators get warnings of close approaches every day and must decide which ones need a maneuver. The decision rests on three things: a screen of predicted orbits, a probability of collision computed from position uncertainty (covariance), and a forecast of how that risk will change as new tracking data arrives. Build a pipeline that screens a small constellation, computes the probability of collision with several standard methods, predicts the final risk from early conjunction data messages (CDMs) with a learned model, and plans the smallest maneuver that brings the risk below a threshold. Two tracks: an open-source track in Tudat, the astrodynamics and orbit-estimation toolkit whose covariance feeds every collision-probability estimate, and a self-contained track that needs no upstream merge.

**Difficulty: Advanced**

**Skills to start:** Python, orbital mechanics basics (two-body motion, reference frames, propagation), linear algebra, probability (Gaussian distributions, covariance), least squares; C++ for Track A.

**Why it is worth solving.** Collision avoidance is now a standing operations function across the industry. SpaceX's Starlink collision-avoidance team owns a "full-stack" automated pipeline in which satellites "autonomously plan and execute collision avoidance maneuvers if they predict a high-risk close approach" ([posting](https://boards.greenhouse.io/spacex/jobs/8923946002)). In India, Pixxel's flight dynamics engineers "provide collision avoidance guidance to protect in-orbit spacecraft" ([posting](https://jobs.techstars.com/companies/pixxel-2/jobs/87224943-sr-flight-dynamics-engineer)). NASA's Conjunction Assessment Risk Analysis team publishes its collision-probability tools as open source ([CARA Analysis Tools](https://github.com/nasa/CARA_Analysis_Tools)), and [CelesTrak SOCRATES](https://celestrak.org/SOCRATES/) publishes close-approach reports for public catalog objects. The AI angle is real: ESA released 13,154 real conjunction events (162,634 CDMs) for a machine-learning competition to predict the final collision risk from early CDMs ([Kelvins challenge](https://kelvins.esa.int/collision-avoidance-challenge/), [arXiv 2008.03069](https://arxiv.org/abs/2008.03069)), and [Kessler](https://github.com/kesslerlib/kessler) is an open machine-learning library for collision avoidance. The hard parts are covariance that is realistic rather than optimistic, probability methods that disagree for long or low-velocity encounters, and a decision rule that keeps both false alarms and missed events low.

**What students learn (technical)**

- Orbit propagation and screening: SGP4 against numerical propagation, time of closest approach and miss distance in the encounter frame
- Covariance: where it comes from (batch least-squares orbit determination), how it propagates, and why it is often too small ([Tudat state estimation](https://docs.tudat.space/en/latest/user-guide/state-estimation.html))
- Probability of collision for short-term encounters: the 2D methods of Foster/Alfano, Chan, Patera and Laas ([Orekit implementations](https://www.orekit.org/site-orekit-latest/apidocs/org/orekit/ssa/collision/shorttermencounter/probability/twod/package-summary.html)), and Monte Carlo as the check
- Conjunction data messages: what each field means and how the risk estimate evolves as the event approaches
- Learning from sequences of CDMs: features, class imbalance, and scoring that penalizes missed high-risk events more than false alarms
- Maneuver planning: the smallest along-track or radial change in velocity that meets a risk threshold, with timing and fuel limits
- Measuring false-alarm and missed-event rates under covariance error

**Track A: open source (Tudat)**

- *Work area, not a fixed issue list.* [tudatpy](https://github.com/tudat-team/tudatpy), the Python interface and C++ core of TU Delft's Tudat, is growing. Issues and pull requests not written by bots went from 158 (May–Jul 2026) to 244 (Aug–Oct), and issues alone from 60 to 97. New issues arrive at 9–34 a month, and 22 more opened in November 1–21. On 2026-11-21, 63 open issues had no assignee and no linked open pull request. In Aug–Oct, 23 pull requests from 7 authors without commit access were merged. Contributions go through forks and pull requests against `develop`, with tests for new code ([CONTRIBUTING](https://github.com/tudat-team/.github/blob/main/CONTRIBUTING.md)). The estimation and covariance code is what produces the uncertainty a collision-probability calculation depends on. The issues below are examples: pick and announce yours in week 1, and post a short design on feature issues before writing code.
- *Example open, unassigned issues (2026-11-21):* [#1027 a priori covariance not correctly used in parameter normalization](https://github.com/tudat-team/tudatpy/issues/1027) · [#1229 estimation uses the wrong weight matrix when observations are rejected](https://github.com/tudat-team/tudatpy/issues/1229) · [#1238 sparse consider covariance matrix](https://github.com/tudat-team/tudatpy/issues/1238) · [#1070 add an SBDB close-approach utility](https://github.com/tudat-team/tudatpy/issues/1070) · [#970 CCSDS tracking data message parser and writer](https://github.com/tudat-team/tudatpy/issues/970)
- *Work:* take two or three issues to merged pull requests. Bug fixes need a reproducer and a regression test that fails before the fix. Two pull requests for #1070 were opened and closed, so ask on the issue before starting it. Then use your fixed estimation code to produce orbit covariances for the Track B pipeline, and measure how the fix changes the computed collision probability.
- *Deliverables:* merged fixes with tests; before-and-after covariance and collision-probability results on one test case.

**Track B: self-contained**

- Propagate public orbits from [Space-Track](https://www.space-track.org/documentation) (free account) with [Orekit](https://www.orekit.org/) (Python through [orekit-jpype](https://pypi.org/project/orekit-jpype/)) or tudatpy, screen a small constellation, and reproduce several SOCRATES close-approach reports.
- Compute the probability of collision for each event with at least three 2D methods and a Monte Carlo check, and cross-check against NASA CARA's tools on their published test cases.
- Train a model on the ESA challenge data to predict the final risk from early CDMs (scikit-learn, PyTorch or Kessler), and compare it with the baseline of using the latest reported risk.
- Plan the smallest maneuver that brings the risk below a threshold, with fuel and timing limits, then run Monte Carlo cases with covariance errors to measure false alarms and missed events.
- *Deliverables:* the pipeline with tests; risk-model scores on the ESA test set against the latest-risk baseline; maneuver results with false-alarm and missed-event rates.

**Timeline**

1. Weeks 1–2: install tudatpy and Orekit, propagate public orbits and reproduce several SOCRATES reports; claim issues (Track A) or download the ESA challenge data (Track B).
2. Weeks 3–4: compute collision probability with several methods and a Monte Carlo check; reproduce the chosen issues with tests (Track A).
3. Weeks 5–7: train and score the risk model against the latest-risk baseline (Track B), or fix the issues (Track A).
4. Weeks 8–9: plan maneuvers under fuel and timing limits; feed fixed covariances into the pipeline (Track A).
5. Weeks 10–11: run Monte Carlo cases with covariance errors and measure false-alarm and missed-event rates.
6. Week 12: write up.

**Industry benchmark.** The [ESA Collision Avoidance Challenge](https://kelvins.esa.int/collision-avoidance-challenge/) data and scoring: 13,154 training and 2,167 test events, scored by the mean squared error on high-risk events (final risk of at least 10⁻⁶) divided by the F2 score, which penalizes missed high-risk events more than false alarms. Report the latest-risk baseline next to your model. For collision probability, cross-check against [NASA CARA Analysis Tools](https://github.com/nasa/CARA_Analysis_Tools) and Orekit's Alfano, Chan, Laas and Patera implementations, with Monte Carlo as the reference. For screening, compare miss distance and time of closest approach with [CelesTrak SOCRATES](https://celestrak.org/SOCRATES/).

**Team.** One student owns propagation, screening and the Tudat fixes, one the collision-probability methods and the risk model, and one maneuver planning and Monte Carlo evaluation. About 12–15 hours a week each.

**Who's hiring**

- *US:* [SpaceX](https://boards.greenhouse.io/spacex/jobs/8923946002), [True Anomaly](https://job-boards.greenhouse.io/trueanomalyinc/jobs/5206220007)
- *India:* [AST SpaceMobile](https://job-boards.greenhouse.io/astspacemobile/jobs/4704625005)
- *Indian startups in this area:* [Digantara](https://analyticsindiamag.com/ai-news-updates/digantara-raises-50-mn-to-expand-space-surveillance), [Pixxel](https://jobs.techstars.com/companies/pixxel-2/jobs/87224943-sr-flight-dynamics-engineer)
- *Job listings, November 2026:* satellite: US 3,295, India 13,219 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: satellites and aerospace 1.8% → 2.4% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for collision-avoidance, flight-dynamics, orbit-determination and space-safety roles. Barrier: medium to high (orbital mechanics, estimation and statistics).
