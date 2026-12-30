<div align="center">
  <img src="./assets/control-room-banner.png" alt="Cloud-native DevOps, Kubernetes and AI platform engineering control room" width="100%" />

  <h1>Purushotham Dakkipuram</h1>
  <h3>Azure DevOps Engineer · AKS / Kubernetes · Cloud Platform Reliability</h3>
  <p><strong>I build, ship and operate cloud-native delivery platforms — then turn production incidents into reusable engineering improvements.</strong></p>

  <p>
    <a href="mailto:purushothamd23@gmail.com"><img src="https://img.shields.io/badge/Email-Contact_me-0F172A?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
    <a href="https://github.com/Purushotham9010?tab=repositories"><img src="https://img.shields.io/badge/GitHub-Explore_projects-181717?style=for-the-badge&logo=github&logoColor=white" alt="Projects" /></a>
    <img src="https://img.shields.io/badge/Location-Bengaluru%2C_India-0E7490?style=for-the-badge" alt="Bengaluru, India" />
  </p>

  <p>
    <img src="https://img.shields.io/badge/Microsoft_Azure-0078D4?style=flat-square&logo=microsoftazure&logoColor=white" alt="Azure" />
    <img src="https://img.shields.io/badge/Azure_DevOps-0078D7?style=flat-square&logo=azuredevops&logoColor=white" alt="Azure DevOps" />
    <img src="https://img.shields.io/badge/Kubernetes-326CE5?style=flat-square&logo=kubernetes&logoColor=white" alt="Kubernetes" />
    <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker" />
    <img src="https://img.shields.io/badge/Helm-0F1689?style=flat-square&logo=helm&logoColor=white" alt="Helm" />
    <img src="https://img.shields.io/badge/Terraform-844FBA?style=flat-square&logo=terraform&logoColor=white" alt="Terraform" />
  </p>
</div>

---

## 10-second recruiter snapshot

| I can own | Evidence from my experience |
| --- | --- |
| **Build** | Reusable Azure DevOps and GitLab CI/CD pipelines, YAML templates, Docker builds and automated versioning |
| **Ship** | ACR image promotion, Helm releases, environment approvals and multi-stage deployment workflows |
| **Operate** | Enterprise AKS workloads, ingress/gateway routing, health probes, capacity and production troubleshooting |
| **Secure** | SAST/OSS scanning, Azure Key Vault, HashiCorp Vault, RBAC and Azure Workload Identity |
| **Improve** | Root-cause analysis, release standardization, reliability fixes and documented operational learning |

<p align="center">
  <img src="./assets/impact-strip.svg" alt="Professional engineering impact" width="100%" />
</p>

<sub>The metrics above describe professional experience. Client source code, tenant information, credentials, internal URLs and production logs are not published here.</sub>

---

## 🟢 DevOps control room

[![Profile Pulse](https://github.com/Purushotham9010/Purushotham9010/actions/workflows/update-profile.yml/badge.svg)](https://github.com/Purushotham9010/Purushotham9010/actions/workflows/update-profile.yml)

<!-- PROFILE-PULSE:START -->
| Signal | Current status |
| --- | --- |
| **Building** | Kubernetes Incident Triage Agent — read-only, evaluation-driven and designed for synthetic incident data |
| **Next milestone** | Define incident schema, diagnosis rubric and first reproducible CrashLoopBackOff scenario |
| **Learning focus** | AI agent evaluation, secure tool access, MCP integrations and production observability |
| **Open to** | Azure DevOps, AKS/Kubernetes, Platform Engineering, SRE and AI Platform Engineering roles |
| **Last updated** | 2026-12-30 |
<!-- PROFILE-PULSE:END -->

This block is generated from `profile-status.json` by a small Python script and GitHub Actions workflow in this repository. It is intentionally simple: the automation itself is part of the portfolio.

---

## 🧭 Platform delivery map

```mermaid
flowchart LR
    A[Source & Pull Request] --> B[Reusable YAML Pipeline]
    B --> C[SAST / OSS / Container Scan]
    C --> D[Docker Build & Version Tag]
    D --> E[Azure Container Registry]
    E --> F[Helm Release]
    F --> G[AKS Workload]
    G --> H[AGIC / NGINX Gateway / HTTPRoute]
    G --> I[Azure Monitor / App Insights / Prometheus]
    I --> J[Evidence-driven RCA]
    J --> B
```

**Typical ownership:** source validation → security gates → image promotion → Kubernetes release → gateway routing → telemetry → controlled remediation.

---

## 🧪 Sanitized incident casebook

These are generalized troubleshooting patterns from professional work. They contain no client identifiers, secrets or internal configuration.

<details>
<summary><strong>Identity failure — workload could not obtain an Azure token</strong></summary>

- **Signal:** `invalid_client` / federated identity mismatch.
- **Isolation:** Checked the pod's service account, workload-identity annotations, projected token variables and federated subject.
- **Resolution pattern:** Corrected the service-account client ID and identity federation mapping, then restarted and revalidated token acquisition.
- **What this demonstrates:** Azure Workload Identity, Kubernetes service accounts, Entra ID federation and evidence-based authentication troubleshooting.

</details>

<details>
<summary><strong>Gateway failure — service worked internally but returned 502 externally</strong></summary>

- **Signal:** Internal service call succeeded while external gateway traffic failed.
- **Isolation:** Validated service ports, endpoint slices, route acceptance, backend references and protocol expectations.
- **Resolution pattern:** Corrected the backend port / route policy and verified the rendered gateway configuration before retesting.
- **What this demonstrates:** Kubernetes networking, Gateway API / HTTPRoute, ingress troubleshooting and layered fault isolation.

</details>

<details>
<summary><strong>Long-running API request ended prematurely</strong></summary>

- **Signal:** Connection reset or premature response termination during larger requests.
- **Isolation:** Compared application behavior, replica count, resource pressure and gateway timeout configuration.
- **Resolution pattern:** Applied a route-level proxy timeout policy, verified the generated proxy configuration and continued concurrency testing.
- **What this demonstrates:** Platform policy configuration, timeout diagnosis and safe production verification.

</details>

<details>
<summary><strong>CI build failed with “no space left on device”</strong></summary>

- **Signal:** Container build failed during publish/copy operations.
- **Isolation:** Checked Docker root directory, filesystem utilization and largest directories on the self-hosted agent.
- **Resolution pattern:** Cleaned stale Docker data and planned Docker storage on a dedicated data disk to prevent recurrence.
- **What this demonstrates:** Linux diagnostics, Docker storage, self-hosted agent operations and preventive capacity engineering.

</details>

> **Operating method:** collect evidence → identify the failing layer → change one controlled variable → verify end to end → document the reusable learning.

---

## 🚀 Public proof of work

### 1. [Stock Market Mentor — Indian Investor Edition](https://github.com/Purushotham9010/stock-market-mentor)

AI-assisted browser learning application with a structured curriculum, multi-provider LLM integration and GitHub Actions-based delivery.

`HTML` · `JavaScript` · `LLM APIs` · `Prompt Engineering` · `GitHub Actions`

### 2. Kubernetes Incident Triage Agent — currently building

A read-only troubleshooting assistant that will analyze synthetic Kubernetes events, logs and manifests; produce an evidence-linked diagnosis; and be evaluated against known incident outcomes.

Planned proof points: containerization, CI/CD, tool permissions, evaluation dataset, architecture diagram and operational runbook.

### 3. AI Summary Agent — portfolio roadmap

A containerized summarization agent with API deployment, secure configuration, CI/CD and observability. It will use public or synthetic data only.

<details>
<summary><strong>Older learning repositories</strong></summary>

My earlier Docker, NGINX, Git and GitLab CI/CD repositories document the beginning of my hands-on learning. I am progressively cleaning, documenting and upgrading them before featuring them as primary portfolio projects.

</details>

---

## 🧰 Engineering stack by depth

| Domain | Hands-on tools and practices |
| --- | --- |
| **Azure & cloud** | AKS, ACR, Key Vault, Application Gateway, Azure Monitor, Application Insights, VMs, Storage, Azure SQL, Azure CLI |
| **Containers** | Kubernetes, Docker, Helm, kubectl, Deployments, Services, Ingress, CronJobs, probes, resources, ServiceAccounts |
| **CI/CD** | Azure DevOps, reusable YAML templates, GitLab CI/CD, GitHub Actions, Jenkins, image promotion, release controls |
| **IaC & automation** | Terraform, Ansible, Bash, YAML, Linux automation |
| **Security** | SAST, OSS scanning, container scanning, RBAC, Workload Identity, HashiCorp Vault, Azure Key Vault |
| **Networking & reliability** | AGIC, NGINX Gateway Fabric, Gateway API, HTTPRoute, DNS, TLS, 502s, timeouts, internal service connectivity |
| **Observability** | Azure Monitor, Application Insights, Prometheus, Grafana, Splunk, logs, events and root-cause analysis |
| **AI platform learning** | Google ADK, Gemini agents, agent evaluation, access governance, Model Armor, MCP and secure agent deployment concepts |

---

## 🎓 Credentials and learning

- **Microsoft Azure:** AZ-104 completed; AZ-900; AI-900.
- **Developer productivity:** GitHub Copilot learning credential.
- **Google Cloud AI:** 6 hands-on skill badges — 4 Advanced and 2 Intermediate — covering ADK agents, evaluation, Gemini integration, access governance, Model Armor and Antigravity.

<details>
<summary><strong>Google Cloud skill badges</strong></summary>

1. Evaluate and Improve Agent Development Kit Agents
2. Govern Agent Access with Gemini platform
3. Deploy Gemini with Workspace Data Sources and Model Armor
4. Add Agents to Gemini
5. Deploy an Agent with Agent Development Kit (ADK)
6. Accelerate Development with Antigravity

</details>

---

<div align="center">

## 🤝 Let's build reliable platforms

I am interested in roles where I can combine **Azure DevOps, Kubernetes operations, release engineering, production troubleshooting and platform automation** — while continuing to grow toward **AI Platform Engineering**.

**Bengaluru · Hyderabad · Pune · Remote (India)**

<a href="mailto:purushothamd23@gmail.com"><img src="https://img.shields.io/badge/Start_a_conversation-0EA5E9?style=for-the-badge&logo=gmail&logoColor=white" alt="Contact me" /></a>
<a href="https://github.com/Purushotham9010?tab=repositories"><img src="https://img.shields.io/badge/Review_my_work-111827?style=for-the-badge&logo=github&logoColor=white" alt="Review my repositories" /></a>

<sub>Secure delivery · Reliable platforms · Continuous improvement</sub>

</div>
