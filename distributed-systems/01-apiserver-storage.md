# Kubernetes API server storage: watch cache and consistent reads

**12 weeks · laptop (Linux or macOS with Docker, 16 GB RAM); no GPU or LLM API credits needed.** Every controller in a Kubernetes cluster reads and watches objects through the API server. The API server keeps an in-memory copy of the cluster's state, called the watch cache, so it can answer thousands of these clients without sending every request to its database (etcd). Keeping that copy fast and exactly in step with the database is one of the hard problems in running very large clusters. Fix correctness and scaling problems in the watch cache. Two tracks: an open-source track in Kubernetes and a self-contained track that needs no upstream merge.

**Difficulty: Intermediate**

**Skills to start:** Go, Linux, basic distributed systems (replication, consistency).

**Why it is worth solving.** AI training and inference are pushing Kubernetes clusters to new sizes. Amazon EKS supports 100,000 nodes per cluster for "AI/ML training and inference workloads" ([AWS](https://aws.amazon.com/about-aws/whats-new/2025/07/amazon-eks-100000-worker-nodes-per-cluster/)). Google built a 130,000-node GKE cluster for AI workloads and reports that at this size "the sheer volume of read requests to the API server can overwhelm the central object datastore" ([Google Cloud](https://cloud.google.com/blog/products/containers-kubernetes/how-we-built-a-130000-node-gke-cluster/)). The watch cache is what absorbs those reads. With consistent reads from cache ([KEP-2340](https://github.com/kubernetes/enhancements/tree/master/keps/sig-api-machinery/2340-Consistent-reads-from-cache)) and initial lists streamed through watches ([KEP-3157](https://github.com/kubernetes/enhancements/tree/master/keps/sig-api-machinery/3157-watch-list)), the API server answers more requests from memory instead of from etcd, so a bug in the cache becomes a wrong answer for every controller that relies on it.

**What students learn (technical)**

- Kubernetes resource versions and watch semantics: what a resource version means, replaying changes from one, and "410 Gone" when a watch falls too far behind ([API concepts](https://kubernetes.io/docs/reference/using-api/api-concepts/))
- How the API server's watch cache works ([cacher](https://github.com/kubernetes/kubernetes/tree/master/staging/src/k8s.io/apiserver/pkg/storage/cacher)): resource versions, initial lists, progress notifications, and re-initialization
- Consistency guarantees: what "consistent read from cache" promises and how to test it (linearizability checking with [Porcupine](https://github.com/anishathalye/porcupine))
- Scaling behaviour: how watch fan-out, list size and write rate load the API server
- Kubernetes scalability service-level objectives and how they are measured

**Track A: open source (Kubernetes)**

- *Work area, not a fixed issue list.* The API-server storage area is growing. Kubernetes issues and pull requests labelled `sig/api-machinery` went from 746 (May–Jul 2026) to 933 (Aug–Oct), and those whose titles mention the watch cache or the cacher went from 45 to 94. New `sig/api-machinery` issues arrive at 25–36 a month. Issue supply: on 2026-11-21, 272 open `sig/api-machinery` issues had no assignee, and 196 of them had no linked open pull request. Pick issues in week 1.
- *Who reviews.* SIG API Machinery approvers review this code. In Aug–Oct, 487 `sig/api-machinery` pull requests were merged, and 220 of them came from 77 authors who are not members of the Kubernetes GitHub organization.
- *Contribution rules.* Sign the CNCF CLA through EasyCLA before the first pull request ([pull request guide](https://github.com/kubernetes/community/blob/main/contributors/guide/pull-requests.md)). Claim an issue by commenting `/assign` ([first contribution](https://github.com/kubernetes/community/blob/main/contributors/guide/first-contribution.md)). Tests on a pull request from a non-member run after a member comments `/ok-to-test`. AI tools are allowed, but you must disclose their use in the pull request description and understand every change; AI co-author lines and commit trailers are not allowed, and neither are large AI-generated pull requests ([AI guidance](https://github.com/kubernetes/community/blob/main/contributors/guide/pull-requests.md#ai-guidance)).
- *Example open, unassigned issues (2026-11-21):* [#143854 Lease watches cannot keep up with high Lease write rates](https://github.com/kubernetes/kubernetes/issues/143854) · [#142539 first watch requests fail while storage re-initializes](https://github.com/kubernetes/kubernetes/issues/142539) · [#139250 the watch cache's buffer does not shrink after a burst of events](https://github.com/kubernetes/kubernetes/issues/139250) · [#138761 decode objects without preserving order during watch cache initialization](https://github.com/kubernetes/kubernetes/issues/138761) · [#138728 WatchList on a large collection can leave the watch cache stale and push consistent reads to etcd](https://github.com/kubernetes/kubernetes/issues/138728)
- *Work:* fix two or three of these with tests, and measure the effect at scale.
- *Deliverables:* merged fixes; before-and-after measurements.

**Track B: self-contained**

- Build a small watch cache in Go in front of a Kubernetes API server, the way the API server's own cache sits in front of etcd: list and watch objects, serve reads from memory, and recover from "410 Gone" and API server restarts.
- Check it with a linearizability checker (Porcupine) under injected failures (restarts, network delays), and measure how many requests it keeps away from the API server.
- *Deliverables:* the cache with tests; a correctness report under failures; API server load with and without the cache.

**Timeline**

1. Weeks 1–2: run a local cluster with [kind](https://kind.sigs.k8s.io/); trace one list and one watch through the API server; watch resource versions change and trigger a "410 Gone".
2. Weeks 3–5: reproduce two open issues (Track A) or build the basic cache (Track B).
3. Weeks 6–9: fix the issues with tests (Track A) or add consistency and failure handling (Track B).
4. Weeks 10–11: measure at scale with simulated nodes.
5. Week 12: write up.

**Industry benchmark.** Kubernetes' [scalability service-level objectives](https://github.com/kubernetes/community/blob/main/sig-scalability/slos/slos.md) (API call and watch latency), measured with [ClusterLoader2](https://github.com/kubernetes/perf-tests/tree/master/clusterloader2) on thousands of simulated nodes from [KWOK](https://github.com/kubernetes-sigs/kwok); requests reaching etcd; linearizability checks with Porcupine.

**Team.** One student owns the storage and watch layer, one the fixes or the cache, and one scale measurement and testing. About 12–15 hours a week each.

**Who's hiring**

- *US:* [CoreWeave](https://job-boards.greenhouse.io/coreweave/jobs/4724129006), [OpenAI](https://jobs.ashbyhq.com/openai/ca300a6d-a2a7-4580-aad7-323fbdfee7b1)
- *India:* [Red Hat](https://builtin.com/job/software-engineer-rhacm-golang-kubernetes-openshift/9622256), [Databricks](https://databricks.com/company/careers/open-positions/job?gh_jid=8829029002)
- *Indian startups in this area:* [TrueFoundry](https://wellfound.com/company/truefoundry), [Neysa](https://entrackr.com/news/gen-ai-startup-neysa-turns-unicorn-after-blackstone-led-12-bn-funding-11109995)
- *Job listings, November 2026:* Kubernetes: US 10,104, India 22,948; site reliability engineer: US 2,107, India up to 13,112; platform engineer: US 751, India up to 24,696; distributed systems: US 5,617, India up to 29,100 (US from Dice, India from Naukri; "up to" marks an upper bound, because Naukri's search for a multi-word term also counts postings that contain the words separately)
- *Hiring trend, past year:* US: distributed systems 4.2% → 5.5% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for Kubernetes control-plane, platform and distributed-systems roles. Barrier: medium.
