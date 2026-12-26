![devsecops-pipeline](assets/banner.svg)

[![pipeline](https://github.com/thesalmanahmd/devsecops-pipeline/actions/workflows/pipeline.yml/badge.svg)](https://github.com/thesalmanahmd/devsecops-pipeline/actions/workflows/pipeline.yml)

A GitHub Actions pipeline that takes a small API from commit to signed container image. The app is simple on purpose. The pipeline is the project.

```mermaid
flowchart LR
  A[Commit] --> B[Tests]
  A --> C[Source scans]
  B --> D[Build image]
  C --> D
  D --> E[Smoke test]
  E --> F[Trivy gate]
  F --> G[SBOM]
  G --> H[Push]
  H --> I[Sign and verify]
```

## What each step protects against

| Step | Tool | Stops |
|---|---|---|
| Tests and lint | pytest, Ruff | Broken code |
| Secret scan | Gitleaks | Credentials anywhere in Git history |
| Code scan | Bandit | Common insecure Python patterns |
| Dependency scan | pip-audit | Packages with known vulnerabilities |
| Smoke test | Docker | Images that need root or a writable disk |
| Image scan | Trivy | Fixable high and critical vulnerabilities |
| SBOM | Syft | Not knowing what is inside an image |
| Signature | Cosign | Images that did not come from this pipeline |

Pull requests run everything up to the SBOM. Only `main` can push and sign.

## Design choices

- **No stored secrets.** GitHub's short-lived token pushes the image, and Cosign signs with the workflow's identity.
- **Pinned actions.** Every action uses a full commit hash, so a moved tag cannot change the pipeline.
- **Least privilege.** Jobs start with read-only access. Only the image job can write packages.

## Run it locally

```bash
pip install -r requirements-dev.txt
pytest

docker build -t release-info .
docker run --rm --read-only --cap-drop ALL -p 8080:8080 release-info
curl localhost:8080/healthz
```

## Verify an image

Copy an image digest from this repository's package page, then run:

```bash
cosign verify \
  --certificate-identity https://github.com/thesalmanahmd/devsecops-pipeline/.github/workflows/pipeline.yml@refs/heads/main \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  ghcr.io/thesalmanahmd/devsecops-pipeline@sha256:<digest>
```

## Where it fits

| Stage | Project |
|---|---|
| **DevSecOps:** build, scan and sign | This project |
| **DevOps:** deploy from Git and repair drift | [gitops-platform](https://github.com/thesalmanahmd/gitops-platform) |
| **AIOps:** diagnose and respond | [agentic-incident-response](https://github.com/thesalmanahmd/agentic-incident-response) |

Each one runs on its own.
