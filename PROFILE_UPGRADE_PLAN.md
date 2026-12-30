# Recruiter-focused GitHub upgrade plan

## Priority 0 — security

- Revoke or rotate the exposed SSH private key in `my-nginx-app`.
- Remove the key files and enable push protection.

## Priority 1 — profile clarity

- Publish the new control-room README at the repository root.
- Add a real display name, concise bio, location and email in GitHub profile settings.
- Add a repository description and topics to the profile repository.

Suggested profile bio:

`Azure DevOps & AKS Engineer | Kubernetes · CI/CD · Terraform · Platform Reliability | Building toward AI Platform Engineering`

## Priority 2 — clean pinned repositories

Pin no more than four repositories after cleanup:

1. `stock-market-mentor` — shipped AI application.
2. Kubernetes Incident Triage Agent — when the first working version is public.
3. AI Summary Agent — when containerized and deployed.
4. DevOps Troubleshooting Casebook — sanitized diagrams, commands and lessons.

Temporarily unpin tutorial or default-template repositories until their documentation and code are upgraded.

## Priority 3 — improve existing repositories

### stock-market-mentor

- Add a working live demo.
- Add a 60–90 second GIF or screenshot.
- Add an architecture section and security note about API keys.
- Add repository description and topics.

### simple-docker-app

- Remove committed `node_modules`.
- Replace the default GitLab README.
- Add tests, a health endpoint and a clean multi-stage Dockerfile.
- Add GitHub Actions or retain GitLab CI with a documented migration comparison.

### gitlabci-cdoverview

- Replace the default GitLab README.
- Convert the notes into a practical CI/CD reference with diagrams and sample pipelines.
- Add examples for caching, artifacts, environments, approvals and security scans.

### my-nginx-app

- Complete the security remediation first.
- Add an architecture diagram and safe deployment instructions.
- Add Kubernetes readiness/liveness probes and a CI validation workflow.

## Priority 4 — create proof, not decoration

Each featured repository should contain:

- A one-line problem statement.
- Architecture diagram.
- Live demo or reproducible local setup.
- CI/CD workflow.
- Test or validation evidence.
- Security considerations.
- Troubleshooting / lessons learned.
- Meaningful incremental commits.

## Priority 5 — add one public collaboration signal

Submit one small, useful pull request to an open-source project related to Kubernetes, Helm, Azure, Terraform or documentation. A merged contribution demonstrates collaboration better than additional profile badges.
