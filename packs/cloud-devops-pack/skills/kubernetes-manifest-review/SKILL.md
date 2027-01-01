---
name: kubernetes-manifest-review
description: Reviews Kubernetes YAML or Helm output for excessive privileges, exposed services, weak RBAC and missing limits. Use when someone shares manifests or asks whether a deployment is secure.
---

# Kubernetes manifest review

Review what the cluster will receive, not only the template.

## Steps

1. For Helm or Kustomize, render the result locally with `helm template` or `kubectl kustomize`.
2. Ask what the workload does, who reaches it and whether the cluster is shared.
3. Check the workload, permissions, network and secrets.
4. Give a corrected manifest and a safe order for deploying it.

## Workload

A good starting point for the container is:

```yaml
securityContext:
  runAsNonRoot: true
  allowPrivilegeEscalation: false
  readOnlyRootFilesystem: true
  capabilities:
    drop: ["ALL"]
  seccompProfile:
    type: RuntimeDefault
```

The image must support it. Add a writable `emptyDir` only where needed. Flag `privileged`, `hostPath`, `hostNetwork`, `hostPID`, images without a fixed version and missing memory limits.

## Permissions

- Each app has its own service account.
- `automountServiceAccountToken: false` is used if the app does not call the Kubernetes API.
- RBAC rules avoid `*`, cluster-wide access and the ability to read every Secret. Creating pods can also give indirect access to Secrets.

## Network and secrets

- Only the necessary services are public.
- NetworkPolicies limit traffic, and the cluster's network plugin supports them.
- Secrets are not in Git. Kubernetes Secrets are encoded in Base64, which is not encryption.

## Report

List findings by severity with the resource, field, reason and change. Separate improvements that could stop the app from working.

## Rules

- Do not apply anything without approval. Check the current context first.
- Test in a non-production environment.
- Never print the contents of Secrets.
