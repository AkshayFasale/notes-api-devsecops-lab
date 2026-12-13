# Notes API: DevSecOps Pipeline Lab (GitHub Actions)

A hands-on lab where **you** build a secure CI/CD pipeline, one stage at a time,
for a tiny Flask API. The app and Terraform contain **deliberate security bugs**.
Each stage you add should catch one of them, and then you fix it.

## Where we're heading

```mermaid
flowchart LR
    dev[Developer push / PR] --> s1

    subgraph CI["CI: shift-left security gates (every PR)"]
      s1[Unit tests] --> s2[Secrets scan<br/>Gitleaks]
      s2 --> s3[SAST<br/>Bandit + CodeQL]
      s3 --> s4[SCA<br/>pip-audit + Dependabot]
      s4 --> s5[Docker build<br/>+ Trivy image scan + SBOM]
      s5 --> s6[IaC scan<br/>Checkov]
      s6 --> s7[DAST<br/>OWASP ZAP]
    end

    subgraph CD["CD: main branch only"]
      p1[Push image to GHCR] --> p2[Sign image<br/>cosign]
      p2 --> d1[Deploy to staging<br/>Azure via OIDC]
      d1 --> a{Manual approval}
      a --> d2[Deploy to production]
    end

    s7 --> p1
```

## Stages (do them in order)

| # | Stage | JD keyword it covers | What it should catch in this repo |
|---|-------|----------------------|-----------------------------------|
| 0 | Repo setup, run locally | Git, Linux | - |
| 1 | First workflow: tests | GitHub Actions, CI | - |
| 2 | Secrets scanning | secrets management | a secret you plant on purpose |
| 3 | SAST | SAST, OWASP Top 10 | 3 code bugs in `app/main.py` |
| 4 | SCA | SCA, CVSS, vulnerability remediation | a vulnerable dependency |
| 5 | Dockerfile + container scan + SBOM | Docker, Trivy | root user, base image CVEs |
| 6 | IaC scanning | Terraform, IaC security | 4 Azure misconfigurations |
| 7 | DAST | DAST, OWASP | missing security headers |
| 8 | Publish, sign, harden the pipeline | least privilege, supply chain | unpinned actions, broad token |
| 9 | CD to Azure (OIDC + environments) | Azure, IAM, RBAC | - |
| 10 | Stretch: AKS + Helm, monitoring | Kubernetes, Helm, Prometheus/Grafana | - |

## Run it locally

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
pytest -q
python -m app.main          # then open http://localhost:8080/health
```

## Rules of the lab

1. Write every workflow file yourself. Copy-paste only after you understand each line.
2. Let a stage **fail first**, read the finding, then fix the code (or justify a suppression).
3. After each stage, write 2 to 3 lines in `NOTES.md`: what the tool does, what it found, how you fixed it.
   That file becomes your interview story.
