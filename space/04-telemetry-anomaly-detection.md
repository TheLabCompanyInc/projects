# Telemetry anomaly detection for satellite operations

**Taken by:** Mar Baselios College of Engineering and Technology (MBCET), December 2026.

**12 weeks · laptop.** A satellite sends back thousands of telemetry channels, and operators cannot watch them all. Anomaly detectors flag unusual behavior, but they raise too many false alarms and seldom say why. Build a detector for real satellite telemetry that uses relationships between channels, including a zero-shot time-series foundation model as one forecaster, score it on ESA's public anomaly benchmark, and give operators a triage view that names the channels and time window behind each alert. Two tracks: an open-source track in Darts, a time-series forecasting and anomaly-detection library, and a self-contained track that needs no upstream merge.

**Difficulty: Beginner to intermediate**

**Skills to start:** Python, pandas, basic machine learning (train/validation/test splits, overfitting), PyTorch basics, time-series basics (trend, seasonality, lags).

**Why it is worth solving.** Automating fault detection and triage is now part of operating any satellite fleet. SpaceX's on-orbit operations engineers build software "that automates fault detection, response, and operational workflows" and "enable[s] real-time anomaly triage" ([posting](https://boards.greenhouse.io/spacex/jobs/8706537002)). Planet's space operations engineers "triage anomalies" and "debug on-orbit satellite anomalies" ([posting](https://job-boards.greenhouse.io/planetlabs/jobs/8276027)), and True Anomaly hires data scientists to "deploy real-time anomaly detection systems" ([posting](https://job-boards.greenhouse.io/trueanomalyinc/jobs/5228130007)). ESA, Airbus Defence and Space and KP Labs released a benchmark of real telemetry from ESA missions, annotated by spacecraft operations engineers, with metrics designed for operations ([ESA-ADB](https://github.com/kplabs-pl/ESA-ADB), [arXiv 2406.17826](https://arxiv.org/abs/2406.17826)). The AI angle: pretrained time-series foundation models such as Chronos-2 forecast without training ([arXiv 2510.15821](https://arxiv.org/abs/2510.15821)), and Darts can turn any forecaster into an anomaly scorer by comparing forecasts with actual values ([ForecastingAnomalyModel](https://unit8co.github.io/darts/generated_api/darts.ad.anomaly_model.forecasting_am.html)). Whether a zero-shot model matches a detector trained per mission, such as NASA JPL's Telemanom ([arXiv 1802.04431](https://arxiv.org/abs/1802.04431)), is an open question that this project can measure.

**What students learn (technical)**

- Time-series anomaly detection: forecasting-based, reconstruction-based and filtering-based scorers, and how a threshold turns scores into alarms ([Darts anomaly detection](https://unit8co.github.io/darts/generated_api/darts.ad.html))
- Multivariate telemetry: relationships between channels, rare nominal events, and mission phases
- State-space models and Kalman filtering as anomaly detectors ([Darts Kalman filter](https://unit8co.github.io/darts/generated_api/darts.models.filtering.kalman_filter.html))
- Zero-shot forecasting with pretrained foundation models, and when they fail on unfamiliar signals
- Event-wise evaluation for operations: precision and recall over anomaly events rather than single points, and detection timing
- Explaining alerts: feature attribution with SHAP ([Darts ShapExplainer](https://unit8co.github.io/darts/generated_api/darts.explainability.shap_explainer.html)) and naming the channels and window that caused an alert
- Testing a tool with users on held-out anomalies

**Track A: open source (Darts)**

- *Work area, not a fixed issue list.* [Darts](https://github.com/unit8co/darts) is growing. Issues and pull requests not written by bots went from 75 (May–Jul 2026) to 154 (Aug–Oct), and issues alone from 9 to 43. New issues arrive at 2–34 a month, with 34 in October and 28 more in November 1–21. On 2026-11-21, 142 open issues had no assignee and no linked open pull request, and 141 of them carried the maintainers' `ok` label. In Aug–Oct, 53 pull requests from 28 authors without write access were merged. Outside pull requests must link an issue that a maintainer has labelled `ok`, and contributors must say which AI tools they used ([CONTRIBUTING](https://github.com/unit8co/darts/blob/master/CONTRIBUTING.md)). The issues below are examples: comment on yours in week 1 and agree the approach with a maintainer before coding.
- *Example open, unassigned issues (2026-11-21):* [#723 optionally return the inferred Kalman state, for anomaly detection](https://github.com/unit8co/darts/issues/723) · [#1383 improve the Kalman filter: initial state and multiple series](https://github.com/unit8co/darts/issues/1383) · [#1489 support `multi_models=False` in ShapExplainer](https://github.com/unit8co/darts/issues/1489) · [#2488 SHAP explanations for recursive multi-step forecasts](https://github.com/unit8co/darts/issues/2488) · [#1571 allow irregularly sampled data](https://github.com/unit8co/darts/issues/1571)
- *Work:* take two or three issues to merged pull requests with unit tests. Each one touches what this project uses: Kalman-filter scoring, explanations of forecast-based alerts, or telemetry that is not sampled at a fixed rate. Measure the effect of each change on ESA-ADB scores or explanation quality.
- *Deliverables:* merged pull requests with tests; before-and-after results on the ESA-ADB subset.

**Track B: self-contained**

- Download the ESA Anomalies Dataset and run ESA-ADB's pipeline on its lightweight channel subsets; reproduce the Telemanom baseline.
- Build three detectors in Darts on the same channels: a Kalman-filter scorer, a trained forecaster wrapped in ForecastingAnomalyModel, and the zero-shot Chronos-2 model in the same wrapper (no training). Add one detector that models relationships between channels.
- Score all of them with ESA-ADB's metrics against the published baselines, per mission phase.
- Add a triage view that names the channels and time window behind each alert, and test it with a small group of engineers on held-out anomalies. As an optional stretch, let an LLM draft a triage note from the alert, the channel history and procedures through [Model Context Protocol](https://github.com/modelcontextprotocol/python-sdk) tools, and score the notes on labeled anomalies.
- *Deliverables:* the detectors with tests; ESA-ADB results against baselines; the triage tool and a short user study.

**Hardware and data.** A laptop handles the lightweight channel subsets. ESA-ADB's full pipeline recommends 64 GB of RAM, 512 GB of disk and an NVIDIA GPU, so run the full benchmark on a lab workstation or any cloud GPU instance. Data: [ESA-ADB](https://github.com/kplabs-pl/ESA-ADB) (dataset link in its README) and [Telemanom](https://github.com/khundman/telemanom).

**Timeline**

1. Weeks 1–2: install ESA-ADB and Darts, run the lightweight subset and reproduce the Telemanom baseline; comment on issues (Track A).
2. Weeks 3–5: build the Kalman, trained-forecaster and zero-shot detectors; reproduce the chosen issues with tests (Track A).
3. Weeks 6–8: add the cross-channel detector and score everything with ESA-ADB's metrics; fix issues (Track A).
4. Weeks 9–10: add explanations for each alert and the triage view.
5. Weeks 11–12: test with engineers on held-out anomalies; write up.

**Industry benchmark.** The [ESA Anomaly Detection Benchmark](https://github.com/kplabs-pl/ESA-ADB) ([paper](https://openreview.net/forum?id=bbpRMoatVO)): real telemetry from two ESA missions annotated by spacecraft operations engineers, scored with event-wise, time-aware metrics designed for operations. Report your detectors against the published baselines, including ESA's Telemanom variant, on the same channels and mission phases. The [ESA-ADB Kaggle competition](https://www.kaggle.com/competitions/esa-adb-challenge) gives a public leaderboard for comparison.

**Team.** One student owns data, the ESA-ADB pipeline and evaluation, one the detectors and the Darts pull requests, and one the explanations, triage tool and user study. About 12–15 hours a week each.

**Who's hiring**

- *US:* [SpaceX](https://boards.greenhouse.io/spacex/jobs/8706537002), [True Anomaly](https://job-boards.greenhouse.io/trueanomalyinc/jobs/5228130007), [Planet](https://job-boards.greenhouse.io/planetlabs/jobs/8276027)
- *India:* [Airbus](https://ag.wd3.myworkdayjobs.com/Airbus/job/Bangalore-Area/Artificial-Intelligence-Lead---Airbus-India-Innovation-Centre_JR10422787), [AST SpaceMobile](https://job-boards.greenhouse.io/astspacemobile/jobs/4704625005)
- *Indian startups in this area:* [Pixxel](https://siliconangle.com/2026/09/07/hyperspectral-satellite-startup-pixxel-nabs-100m-investment/), [Dhruva Space](https://analyticsindiamag.com/ai-news/dhruva-space-secures-first-investment-from-indias-antariksh-venture-fund)
- *Job listings, November 2026:* satellite: US 3,295, India 13,219 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: satellites and aerospace 1.8% → 2.4% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for satellite-operations software, mission-operations and time-series machine-learning roles. Barrier: low to medium (Python and basic machine learning).
