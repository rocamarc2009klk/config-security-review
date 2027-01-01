# Cloud and DevOps Pack

Secure cloud accounts, containers, pipelines and releases. Part of the [cybersecurity packs for Claude](https://github.com/rocamarc2009klk/config-security-review).

## Install in Claude Code

```
/plugin marketplace add rocamarc2009klk/config-security-review
/plugin install cloud-devops-pack@rocamarc-security
```

## Skills

| Skill | What it does |
| --- | --- |
| [`iam-policy-review`](skills/iam-policy-review/SKILL.md) | Reviews AWS, Azure or Google Cloud permissions for excessive access and proposes a smaller policy |
| [`storage-exposure-check`](skills/storage-exposure-check/SKILL.md) | Checks whether cloud storage buckets or containers expose files to the public, and closes access without breaking legitimate websites |
| [`terraform-security-review`](skills/terraform-security-review/SKILL.md) | Reviews Terraform or OpenTofu code and plans for public exposure, weak permissions, secrets in state and destructive changes |
| [`kubernetes-manifest-review`](skills/kubernetes-manifest-review/SKILL.md) | Reviews Kubernetes YAML or Helm output for excessive privileges, exposed services, weak RBAC and missing limits |
| [`container-image-hardening`](skills/container-image-hardening/SKILL.md) | Makes Docker or OCI images smaller, reproducible and safer without changing how the application works |
| [`ci-pipeline-hardening`](skills/ci-pipeline-hardening/SKILL.md) | Secures CI/CD pipelines such as GitHub Actions or GitLab CI against stolen secrets, untrusted code and unsafe releases |
| [`secrets-management-plan`](skills/secrets-management-plan/SKILL.md) | Designs how a project should store, deliver, rotate and revoke passwords, API keys and certificates |
| [`network-segmentation-review`](skills/network-segmentation-review/SKILL.md) | Reviews cloud, office or lab network rules to limit what a compromised device could reach |
| [`cloud-logging-check`](skills/cloud-logging-check/SKILL.md) | Checks whether cloud accounts keep the logs and alerts needed to detect and investigate an incident |
| [`release-integrity-check`](skills/release-integrity-check/SKILL.md) | Helps publish software that users can verify, with protected builds, checksums, signatures, provenance and a list of components |

Early-stage skills made with the help of Claude. Use them only on systems and data you own or are allowed to review.
