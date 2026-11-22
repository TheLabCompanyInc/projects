# Remote agent computer: an authenticated MCP server with isolated sandboxes

**12 weeks · laptop with Docker and 16 GB RAM (Linux, or a Linux VM for gVisor); no GPU or LLM API credits needed.** AI agents need a computer of their own: a shell to run commands and a filesystem to read and write, reached over the network through the Model Context Protocol (MCP). Each user's sandbox must stay closed to every other user, to the host and to the credentials of the service that runs it. Build and harden this layer: authenticate MCP clients, give each user an isolated sandbox, and prove the isolation with an attack suite and a load test. Two tracks: an open-source track in Kubernetes agent-sandbox and a self-contained track that needs no upstream merge.

**Difficulty: Intermediate**

**Skills to start:** Python or Go, Docker, Linux shell, HTTP and OAuth basics, Kubernetes basics (pods, services) for Track A.

**Why it is worth solving.** MCP is a common way to give agents tools, and its [authorization specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) requires HTTP servers to act as OAuth 2.1 resource servers. A server must publish [protected resource metadata](https://www.rfc-editor.org/rfc/rfc9728), a small JSON document at a fixed URL that tells clients which authorization server issues its tokens. It must also accept only audience-bound tokens ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)), meaning tokens that name this one server as their intended receiver, so a token stolen from another service is useless here. The spec's [security best practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices) name the attacks that follow when this is done wrong:
- confused deputy: a server that holds more rights than the client is tricked into using them for that client;
- token passthrough: a server forwards the client's token to another service instead of getting its own, so nothing checks who the token was meant for;
- session hijacking: an attacker reuses or guesses another user's session ID.

OWASP's [MCP Top 10](https://owasp.org/www-project-mcp-top-10/) lists token mismanagement, command injection and insufficient authentication among the main risks, and its LLM Top 10 lists [excessive agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/), an agent given more power than its task needs. Open agent sandboxes are being built to meet this need, among them [E2B](https://github.com/e2b-dev/E2B), [microsandbox](https://github.com/superradcompany/microsandbox) and Kubernetes' [agent-sandbox](https://github.com/kubernetes-sigs/agent-sandbox), which hands isolation to gVisor or Kata Containers. Getting authentication and isolation right together is open work: agent-sandbox's own MCP server [ships with no authentication](https://github.com/kubernetes-sigs/agent-sandbox/blob/main/clients/integrations/mcp-server/README.md) and must sit behind an authenticating proxy.

**What students learn (technical)**

- MCP over streamable HTTP: sessions, tools and resources, and testing a server with [MCP Inspector](https://github.com/modelcontextprotocol/inspector)
- The OAuth 2.1 resource-server role: protected resource metadata, audience-bound tokens, scopes (named permissions inside a token), and why a server must never pass a client's token through to another service
- Container isolation layers: [namespaces](https://man7.org/linux/man-pages/man7/namespaces.7.html), cgroups, capabilities, [seccomp](https://docs.docker.com/engine/security/seccomp/) and [user namespaces](https://docs.docker.com/engine/security/userns-remap/), and how [gVisor](https://gvisor.dev/) (a user-space kernel) and [Kata Containers](https://katacontainers.io/) (lightweight VMs) add stronger boundaries
- Kubernetes isolation controls: [RuntimeClass](https://kubernetes.io/docs/concepts/containers/runtime-class/), [Pod Security Standards](https://kubernetes.io/docs/concepts/security/pod-security-standards/) and [NetworkPolicy](https://kubernetes.io/docs/concepts/services-networking/network-policies/)
- Credential scoping for agents: per-sandbox, short-lived tokens, and keeping long-lived secrets out of the agent's process
- Threat modelling and attack suites: cross-tenant file access, path traversal and symlink races in file APIs, container escape, token replay
- Load testing a multi-tenant service and measuring what each isolation layer costs in latency

**Track A: open source (Kubernetes agent-sandbox)**

- *Work area, not a fixed issue list.* agent-sandbox is growing. Issues and pull requests not written by bots went from 560 (May–Jul 2026) to 720 (Aug–Oct), with 226 more in November 1–21. Issues alone went from 110 to 200, and items whose titles mention authentication, MCP, tokens, credentials, secrets, networking or isolation from 39 to 58. On 2026-11-21, 45 open issues had no assignee and no linked open pull request. New issues arrive at 34–99 a month.
- *Who reviews.* 467 pull requests were merged in Aug–Oct. 336 of them came from 90 authors who are neither members of the kubernetes-sigs organization nor repository collaborators.
- *Contribution rules.* You must sign the Kubernetes [CLA](https://git.k8s.io/community/CLA.md) before any pull request is reviewed. CodeRabbit gives a first automated review; apply its suggestions yourself rather than with "Commit suggestion", which adds a bot co-author and fails the CLA check. Pull requests inactive for 15 days are marked stale and closed 15 days later, and maintainers may finish and merge a near-complete pull request themselves ([contributing guide](https://github.com/kubernetes-sigs/agent-sandbox/blob/main/CONTRIBUTING.md)). Merges go through the Prow bot: a member first marks a newcomer's pull request `/ok-to-test`, then it needs `/lgtm` and `/approve` from the [OWNERS](https://github.com/kubernetes-sigs/agent-sandbox/blob/main/OWNERS) file. Comment on an issue with your plan and then `/assign` to claim it in week 1.
- *Example open, unassigned issues (2026-11-21):* [#1045 credential proxy so agents cannot read secrets directly](https://github.com/kubernetes-sigs/agent-sandbox/issues/1045) · [#1580 execution-scoped credentials for reused sandboxes](https://github.com/kubernetes-sigs/agent-sandbox/issues/1580) · [#818 identity-aware and MCP-aware network controls for sandboxes](https://github.com/kubernetes-sigs/agent-sandbox/issues/818) · [#643 per-sandbox network policy management](https://github.com/kubernetes-sigs/agent-sandbox/issues/643) · [#1727 admin API on the sandbox router, secured with mTLS](https://github.com/kubernetes-sigs/agent-sandbox/issues/1727)
- *Work:* deploy agent-sandbox on kind, run its [MCP server](https://github.com/kubernetes-sigs/agent-sandbox/tree/main/clients/integrations/mcp-server), [sandboxd](https://github.com/kubernetes-sigs/agent-sandbox/blob/main/packages/sandboxd/USER_GUIDE.md) and the [router-scoped MCP example](https://github.com/kubernetes-sigs/agent-sandbox/blob/main/examples/router-scoped-mcp-sandbox/README.md), and write cross-sandbox attack tests. Then land two or three changes with tests: one of the issues above, or MCP authorization for the MCP server, proposed as an issue and agreed with maintainers first. Several example issues are design proposals (#1580 already has a merged example and design note); turn one into a small, tested change.
- *Deliverables:* merged changes with tests; the attack tests and their results before and after.

**Track B: self-contained**

- Build an MCP server over HTTP with the [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) that gives each user a Docker sandbox with shell commands and file upload and download.
- Use an existing authorization server, not your own: run [Keycloak](https://www.keycloak.org/securing-apps/mcp-authz-server) in Docker and follow its MCP guide. Your server only plays the resource-server role, with the SDK's token-verifier hooks (see its `simple-auth` example): publish protected resource metadata, and check each token's signature, issuer, expiry, audience and scopes.
- Harden the sandboxes: no privileges, dropped capabilities, seccomp, user namespaces, read-only base image, resource limits, no network by default. Then run the same sandboxes under gVisor and compare.
- Write a threat model and an attack suite drawn from the MCP security best practices and the OWASP MCP Top 10: reach another user's files, the host or the network; replay or pass through tokens; hijack sessions; escape through the file API with `../` paths and symlinks.
- Run the suite against two other open implementations as well as your own: agent-sandbox on kind, with its MCP server behind [oauth2-proxy](https://github.com/oauth2-proxy/oauth2-proxy) and the same Keycloak, and microsandbox (microVMs, on Linux with KVM or an Apple-silicon Mac) through its [MCP server](https://github.com/superradcompany/microsandbox-mcp). Its MCP server talks over a local pipe (stdio), so run only the isolation attacks there. Report any finding privately to the project first.
- *Deliverables:* the server with tests; the threat model; results from 100 concurrent sessions with zero cross-user access; attack-suite results for each implementation and runtime; the latency cost of each hardening step.

**Timeline**

1. Weeks 1–2: run agent-sandbox on kind ([development guide](https://github.com/kubernetes-sigs/agent-sandbox/blob/main/docs/development.md)) and drive its MCP server with MCP Inspector. Pick issues (Track A), or build an MCP server over HTTP and start Keycloak (Track B).
2. Weeks 3–4: write the threat model. Reproduce the chosen issues (Track A), or add token checks against Keycloak and pass the MCP conformance tests (Track B).
3. Weeks 5–8: build the changes with tests (Track A), or add per-user sandboxes, shell, files, hardening and gVisor (Track B).
4. Weeks 9–11: run the attack suite and 100 concurrent sessions and measure overhead (both tracks); also run the suite against agent-sandbox and microsandbox (Track B).
5. Week 12: write up.

**Industry benchmark.** The [MCP conformance tests](https://github.com/modelcontextprotocol/conformance) (server scenarios, plus the auth suite for any client the team writes); every item of the [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) and the MCP security best practices covered by an attack test; container-escape checks from [CDK](https://github.com/cdk-team/CDK) run inside a sandbox; the [CIS Docker Benchmark](https://www.cisecurity.org/benchmark/docker) through [Docker Bench for Security](https://github.com/docker/docker-bench-security), or [kube-bench](https://github.com/aquasecurity/kube-bench) and the Pod Security Standards "restricted" profile on Kubernetes; zero cross-user access across 100 concurrent sessions. For Track A, also run agent-sandbox's [ClusterLoader2 load test](https://github.com/kubernetes-sigs/agent-sandbox/tree/main/dev/load-test) before and after.

**Team.** One student owns the MCP server and authentication, one the fixes or the sandboxes and hardening, and one the attack suite and load testing. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Anthropic](https://job-boards.greenhouse.io/anthropic/jobs/5440427008), [E2B](https://jobs.ashbyhq.com/e2b/98c4b5ca-05c0-4456-9b86-78fa4922d448)
- *India:* [Zscaler](https://job-boards.greenhouse.io/zscaler/jobs/5290020007), [Okta](https://job-boards.greenhouse.io/okta/jobs/8325962)
- *Indian startups in this area:* [Composio](https://jobs.ashbyhq.com/composio/a4046674-59ee-41fd-9045-2a7058a467e1), [Repello AI](https://india.entrepreneur.com/news-and-trends/repello-ai-raises-usd-12-million-seed-round-launches/493191)
- *Job listings, November 2026:* Kubernetes: US 10,104, India 22,948; distributed systems: US 5,617, India up to 29,100 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: AI agents 10.6% → 20.3% and MCP 0.3% → 1.4% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Paper potential: Yes (workshop).** A reusable cross-tenant attack suite for MCP sandbox servers, run against three open implementations (the team's server, agent-sandbox and microsandbox) and three kinds of isolation (runc containers, gVisor and microVMs) with the latency cost of each, is a measurable result that suits a systems-security workshop.

**Job fit.** High for agent-platform, sandbox-infrastructure and security engineering roles. Barrier: medium.
