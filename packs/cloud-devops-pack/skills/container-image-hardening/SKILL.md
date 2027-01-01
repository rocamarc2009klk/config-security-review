---
name: container-image-hardening
description: Makes Docker or OCI images smaller, reproducible and safer without changing how the application works. Use when an image is large, runs as root or has many vulnerability alerts.
---

# Container image hardening

Remove what the application does not need, then prove that it still runs.

## Steps

1. Record the starting point: size, user, open ports, base image and how to test the app.
2. Separate building from running with a multi-stage build.
3. Choose a maintained base image that suits the application. The smallest image is not always the easiest to support.
4. Apply the changes in small steps and test after each one.

## Example

```dockerfile
FROM node:22-slim AS build
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build && npm prune --omit=dev

FROM node:22-slim
WORKDIR /app
ENV NODE_ENV=production
COPY --from=build --chown=node:node /app/node_modules ./node_modules
COPY --from=build --chown=node:node /app/dist ./dist
USER node
CMD ["node", "dist/server.js"]
```

Adapt it to the project, and check that the chosen version is still supported.

## Checks

- `.dockerignore` excludes `.git`, `.env`, local dependencies and test data.
- Secrets use a build secret mount. Deleting a file in a later layer does not remove it from the earlier one.
- The app runs as an ordinary user and writes only where necessary.
- The base image has a fixed version, with a process for updating it.

## Vulnerability alerts

Rebuild with an updated base first. Then decide whether each remaining package is used and has a fix. Zero alerts is not a realistic goal for every image.

## Report

Compare before and after: size, user, alerts from the same scanner and test results.

## Rules

- Do not claim a smaller size or fewer alerts without measuring.
- Do not push images without permission.
