# Infrastructure drift detection and policy guardrails: OpenTofu plans checked by Open Policy Agent

**12 weeks · laptop; a free-tier cloud sandbox account is optional.** Teams describe their cloud infrastructure as code and apply it from Git. Two things go wrong. Someone changes a resource by hand, so the live infrastructure no longer matches the code (drift). Or a change that breaks security policy, such as a public storage bucket or a wildcard permission, is merged and applied. Both are now more likely because more infrastructure code is written by AI assistants. Build a scheduled pipeline that runs an OpenTofu plan, detects drift, checks every plan against policy written in Rego for Open Policy Agent (OPA), and reports without applying anything. Work on OPA itself, the policy engine behind Conftest and many infrastructure policy checks. Two tracks: an open-source track in OPA and a self-contained track that needs no upstream merge.

**Difficulty: Beginner to intermediate**

**Skills to start:** infrastructure as code basics (resources, state, plan and apply), Git and a CI system such as GitHub Actions, JSON, cloud identity and permissions basics; Go helps for Track A.

**Why it is worth solving.** Plan-then-check is the standard guardrail for infrastructure as code. `tofu plan -detailed-exitcode` returns 0 for no changes, 1 for an error and 2 for a non-empty diff ([OpenTofu docs](https://opentofu.org/docs/cli/commands/plan/)), so a scheduled plan against unchanged code is a drift detector. The plan's JSON form can then be tested with policy: OPA documents this for Terraform plans ([OPA Terraform](https://www.openpolicyagent.org/docs/terraform)), [Conftest](https://www.conftest.dev/) wraps it for CI, and scanners such as [Checkov](https://www.checkov.io/) and [Trivy](https://github.com/aquasecurity/trivy) ship built-in checks (Checkov lists over 1,000). Security baselines such as the [CIS Benchmarks](https://www.cisecurity.org/benchmark/amazon_web_services) give the rules. AI makes the check more important, not less. On IaC-Eval, 458 human-written Terraform tasks whose correctness is checked with Rego policies, the best model tested, GPT-4, passed only 19.36% at the first attempt ([NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/f26b29298ae8acd94bd7e839688e329b-Abstract-Datasets_and_Benchmarks_Track.html), [code](https://github.com/autoiac-project/iac-eval)). OPA now documents the same pattern for AI agents: the agent harness asks OPA for a decision before it runs each tool call ([agent tool calling](https://www.openpolicyagent.org/docs/agent-tool-calling)). The hard parts are drift that is noise (provider defaults, version changes), policies that are correct on partial or unknown values in a plan, and clear failure messages that a person, or a model, can act on.

**What students learn (technical)**

- Infrastructure state, locking and remote backends, and how a plan compares code, state and the real resources
- Drift: detecting it with a refresh and a detailed exit code, classifying it (manual change, provider default, version change) and suppressing noise
- Policy as code: Rego rules over a plan's JSON, deny sets with reasons, policy unit tests and coverage ([policy testing](https://www.openpolicyagent.org/docs/policy-testing))
- Schemas and type checking for policy input, so a rule cannot silently match nothing ([JSON Schema in OPA](https://www.openpolicyagent.org/docs/policy-language#using-schemas-to-enhance-the-rego-type-checker))
- Least-privilege CI: short-lived OIDC credentials ([GitHub OIDC](https://docs.github.com/en/actions/security-for-github-actions/security-hardening-your-deployments/about-security-hardening-with-openid-connect)), a read-only plan role and human-only apply
- Keeping secrets out of plan output, PR comments and chat messages
- Measuring a guardrail: detection rate on seeded misconfigurations, false positives and run time

**Track A: open source (Open Policy Agent)**

- *Work area, not a fixed issue list.* OPA is growing. Issues and pull requests not written by bots went from 309 (May–Jul 2026) to 449 (Aug–Oct). Issues alone held steady (57 and 58); the growth is in pull requests. New issues arrive at 16–27 a month. On 2026-11-21, 238 open issues had no assignee and no linked open pull request. In Aug–Oct, 26 authors outside the OPA maintainer team had 38 pull requests merged. OPA asks contributors to open or comment on an issue with a proposal before starting work, to sign off every commit (Developer Certificate of Origin) and to follow its AI-tooling guidelines ([contributing code](https://www.openpolicyagent.org/docs/contrib-code)). The issues below are examples: pick yours in week 1 and comment on the issue before writing code.
- *Example open, unassigned issues (2026-11-21):* [#6527 support `additionalProperties` in JSON Schema checking](https://github.com/open-policy-agent/opa/issues/6527) · [#6480 improve the `rego_type_error` message](https://github.com/open-policy-agent/opa/issues/6480) · [#6393 improve reporting of `rego_unsafe_var_error`](https://github.com/open-policy-agent/opa/issues/6393) · [#9603 `json.patch` panics when a patch removes the root document](https://github.com/open-policy-agent/opa/issues/9603) · [#9000 `allow_net` does not restrict `file://` references in schema built-ins](https://github.com/open-policy-agent/opa/issues/9000)
- *Work:* take two or three issues to merged pull requests. Each one touches this project: schema checking of plan input, error messages that people and models read when a policy fails to compile, built-ins used on plan JSON, and network restrictions on the policy engine. Bug fixes need a reproducer and a regression test that fails before the fix. For the error-message issues, collect real failing policies (including ones written by an AI assistant) before and after.
- *Deliverables:* merged fixes with tests; before-and-after examples of the error messages or behaviour.

**Track B: self-contained**

- Write a small OpenTofu stack with remote state and locking. Use a free-tier account on any major cloud (for example a network, a storage bucket and an identity role), or run it locally against the [Kubernetes provider](https://search.opentofu.org/provider/hashicorp/kubernetes/latest) on a [kind](https://kind.sigs.k8s.io/) cluster.
- Add a scheduled CI job that runs `tofu plan -detailed-exitcode -out` with a read-only role, converts the plan to JSON and summarizes what drifted.
- Write Rego policies with unit tests: no public buckets, encryption required, no wildcard permissions, no open ingress from `0.0.0.0/0`. Gate pull requests on them with Conftest, and run Checkov or Trivy alongside for comparison.
- Seed misconfigurations from [TerraGoat](https://github.com/bridgecrewio/terragoat) and from IaC-Eval tasks generated by an AI model, and change resources by hand to create drift. Measure what each tool catches.
- Report drift and policy failures to a pull-request comment or chat channel with sensitive values redacted. Never apply automatically.
- *Deliverables:* the pipeline and policies with tests; a report on detection rate, false positives and run time per tool, and on how much drift was noise.

**Timeline**

1. Weeks 1–2: build the stack, remote state and the scheduled plan; read OPA's Terraform tutorial; pick issues (Track A).
2. Weeks 3–4: drift detection and the plan summary; reproduce the chosen issues with tests (Track A).
3. Weeks 5–7: Rego policies with tests and the pull-request gate; fix issues (Track A).
4. Weeks 8–9: seeded misconfigurations, AI-generated plans and hand-made drift; compare OPA, Checkov and Trivy.
5. Weeks 10–11: noise reduction, redaction and the failure scenarios (stale lock, version change, missing read permission).
6. Week 12: write up.

**Industry benchmark.** The [CIS Benchmarks](https://www.cisecurity.org/benchmark/amazon_web_services) are the industry baseline for cloud configuration; map each policy to a CIS control. Measure detection on [TerraGoat](https://github.com/bridgecrewio/terragoat), a deliberately vulnerable Terraform project built to test scanners, and on [IaC-Eval](https://github.com/autoiac-project/iac-eval) tasks, whose Rego intent checks give a pass rate for AI-generated infrastructure code. Report detection rate and false positives per tool, not a single score.

**Team.** One student owns the stack, state and CI, one the policies and the Track A fixes, and one the seeded-misconfiguration corpus, measurements and write-up. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Wiz](https://www.wiz.io/careers/job/4711762006/:title?gh_jid=4711762006), [Harness](https://www.harness.io/company/jobs/apply?gh_jid=5249667007&gh_jid=5249667007)
- *India:* [Okta](https://www.okta.com/company/careers/opportunity/8260950?gh_jid=8260950), [Databricks](https://databricks.com/company/careers/open-positions/job?gh_jid=8829029002)
- *Indian startups in this area:* [Zeta](https://jobs.lever.co/zeta/f827a249-2537-4f7f-aade-25b829fc13f2), [Sarvam](https://jobs.ashbyhq.com/sarvam/fcb15601-6440-41f7-aa79-b9992057a4b2)
- *Job listings, November 2026:* DevOps: US 10,879, India 35,125; Kubernetes: US 10,104, India 22,948 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: infrastructure as code 5.2% → 6.2% and security 2.6% → 3.6% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for DevOps, platform, cloud infrastructure and cloud security roles at entry level. Barrier: low (a laptop and an optional free-tier account).
