# Virtual network fault diagnosis: OVN and Open vSwitch for containers and VMs

**12 weeks · Linux laptop or cloud VM with KVM.** Every pod in a Kubernetes cluster, and every virtual machine in a private cloud, gets its network from software. A virtual switch (Open vSwitch) on each host forwards packets according to rules compiled from a higher-level description of switches, routers and firewalls (OVN). When a VM loses connectivity after a live migration, or a firewall rule silently allows too much, the fault can sit in any of four layers: the controller, the compiled rules, the switch or the Linux kernel. Finding it takes real understanding of the stack. Diagnose and fix such faults in OVN-Kubernetes, the OVN-based network layer used for both pods and KubeVirt VMs. Two tracks: an open-source track in OVN-Kubernetes and a self-contained track that needs no upstream merge.

**Difficulty: Intermediate**

**Skills to start:** Go or Python, Linux networking (L2/L3, VLANs, routing, ARP), Kubernetes basics.

**Why it is worth solving.** Virtual machines are moving off VMware onto KVM-based platforms, and most of those platforms network their VMs with Open vSwitch and OVN. Gartner expects more than a third of VMware workloads to run on another platform by 2028 ([The Register](https://www.theregister.com/software/2025/09/11/vmware-to-lose-35-percent-of-workloads-in-three-years/302641)). A January 2026 survey of 302 large North American firms found that 86% are reducing their VMware use ([heise](https://www.heise.de/en/news/Two-years-after-Broadcom-acquisition-VMware-exodus-fails-to-materialize-11193449.html)). [KubeVirt](https://www.cncf.io/projects/kubevirt/), which runs VMs on Kubernetes, became a CNCF Graduated project in November 2026. [OVN-Kubernetes](https://github.com/ovn-kubernetes/ovn-kubernetes/blob/master/ADOPTERS.md) is the default network layer in Red Hat OpenShift and the base of Nutanix's Flow CNI, and NVIDIA runs it in production. OpenStack Neutron documents OVN as a driver ([docs](https://docs.openstack.org/neutron/latest/admin/ovn/index.html)). Engineers who can trace a packet through this stack and fix the fault are needed by cloud providers, platform vendors and the support teams behind them.

**What students learn (technical)**

- Virtual switching: Open vSwitch bridges, OpenFlow tables, the kernel datapath and connection tracking ([OVS tracing](https://docs.openvswitch.org/en/latest/topics/tracing/))
- Network virtualization: OVN logical switches, routers and ACLs, compiled into logical flows and then OpenFlow ([OVN](https://github.com/ovn-org/ovn))
- Overlay networks: Geneve tunnels, MTU and encapsulation overhead, VLANs on physical (localnet) networks
- Kubernetes networking: CNI, Services, NetworkPolicy semantics, egress IPs, user-defined networks for VMs
- VM networking: KubeVirt bridge binding, DHCP for guests, keeping addresses and connections stable across live migration ([live migration](https://kubevirt.io/user-guide/compute/live_migration/))
- Fault localization: tracing a packet logically ([ovn-trace](https://www.ovn.org/support/dist-docs/ovn-trace.8.html), [ovnkube-trace](https://github.com/ovn-kubernetes/ovn-kubernetes/tree/master/go-controller/cmd/ovnkube-trace)) and in the kernel ([retis](https://github.com/retis-org/retis), eBPF), then narrowing the fault to one layer
- Controllers and reconciliation: how stale state builds up and how level-driven controllers repair it

**Track A: open source (OVN-Kubernetes)**

- *Work area, not a fixed issue list.* OVN-Kubernetes is growing. Issues and pull requests not written by bots went from 415 (May–Jul 2026) to 450 (Aug–Oct). 84 open issues had no assignee on 2026-11-21, 49 of them not CI flakes. Pick and announce issues in week 1.
- *Example open, unassigned issues (2026-11-21):* [#7213 NetworkPolicy named ports fall open to all ports](https://github.com/ovn-kubernetes/ovn-kubernetes/issues/7213) · [#7036 live-migratable bridge VMs get no DHCP search domains, breaking Service DNS](https://github.com/ovn-kubernetes/ovn-kubernetes/issues/7036) · [#7050 leaking egress IP mappings break new pods' outbound traffic](https://github.com/ovn-kubernetes/ovn-kubernetes/issues/7050) · [#6706 each pod deletion dumps the whole conntrack table](https://github.com/ovn-kubernetes/ovn-kubernetes/issues/6706) · [#7046 add a MultiNetworkPolicy count metric](https://github.com/ovn-kubernetes/ovn-kubernetes/issues/7046)
- *Work:* reproduce two or three issues on kind with KubeVirt enabled ([OVN-Kubernetes on kind](https://github.com/ovn-kubernetes/ovn-kubernetes/blob/master/docs/installation/launching-ovn-kubernetes-on-kind.md)). Trace each one to the faulty layer, fix it with unit and e2e tests, and measure the effect.
- *Deliverables:* merged fixes with tests; a write-up of each diagnosis showing the trace that found the fault; before-and-after measurements.

**Track B: self-contained**

- Build a lab of KVM VMs on two hosts (or two nested VMs), connected by OVN logical switches and a router over a Geneve tunnel, with a VLAN-backed physical network and a bonded uplink.
- Build a fault library: MTU mismatch across the tunnel, wrong VLAN tag, an ACL that drops or over-allows, a stale MAC binding, a missing logical route, a full conntrack table, and bond failover.
- Write a diagnosis tool that gathers evidence (ovn-trace, `ofproto/trace`, OVS and OVN databases, retis drop reasons) and names the faulty layer and object.
- *Deliverables:* the reproducible lab and fault library; the diagnosis tool with tests; blind-test results (one student injects faults, the tool and the others diagnose them).

**Timeline**

1. Weeks 1–2: bring up OVN-Kubernetes on kind with KubeVirt (Track A) or the OVN lab (Track B). Trace one pod-to-pod and one VM-to-Service packet end to end with ovn-trace and retis; measure baseline iperf3 throughput and latency.
2. Weeks 3–5: reproduce chosen issues (Track A) or build the fault library (Track B).
3. Weeks 6–9: fix issues with tests (Track A) or build the diagnosis tool (Track B).
4. Weeks 10–11: measure network-policy correctness, programming latency and throughput, plus the blind test for Track B.
5. Week 12: write up.

**Industry benchmark.** The upstream Kubernetes [NetworkPolicy e2e suite](https://github.com/kubernetes/kubernetes/tree/master/test/e2e/network/netpol) passing in full; Kubernetes' [network programming latency and in-cluster network latency SLIs](https://github.com/kubernetes/community/blob/master/sig-scalability/slos/slos.md), measured with [ClusterLoader2](https://github.com/kubernetes/perf-tests/tree/master/clusterloader2); iperf3 throughput and latency against the healthy baseline; VM connectivity loss during KubeVirt live migration. For Track B: share of faults localized to the right layer, and time to diagnose.

**Team.** One student owns the cluster or lab and fault injection, one the fixes or the diagnosis tool, and one tracing, testing and measurement. About 12–15 hours a week each.

**Who's hiring**

- *US:* [CoreWeave](https://job-boards.greenhouse.io/coreweave/jobs/4730626006), [Together AI](https://job-boards.greenhouse.io/togetherai/jobs/5224090007)
- *India:* [Nutanix](https://in.linkedin.com/jobs/view/senior-serviceability-engineer-networking-at-nutanix-4477961820), [Everpure](https://job-boards.greenhouse.io/purestorage/jobs/8401469)
- *Indian startups in this area:* [Neysa](https://siliconangle.com/2026/02/16/indias-neysa-raises-1-2b-expand-ai-optimized-cloud-platform/), [Nava](https://india.entrepreneur.com/news-and-trends/greenoaks-leads-usd-22-mn-investment-in-ai-infrastructure/504013)
- *Job listings, November 2026:* Kubernetes: US 10,104, India 22,948; site reliability engineer: US 2,107, India up to 13,112; distributed systems: US 5,617, India up to 29,100 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: networking 1.5% → 2.0% and distributed systems 4.2% → 5.5% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for cloud networking, virtualization platform, serviceability and site reliability roles. Barrier: medium.
