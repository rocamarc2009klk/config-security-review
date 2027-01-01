---
name: storage-exposure-check
description: Checks whether cloud storage buckets or containers expose files to the public, and closes access without breaking legitimate websites. Use when someone asks if an S3 bucket, Azure container or Google Cloud Storage bucket is public.
---

# Storage exposure check

Find out who can read, list and change the files, and whether that is intended.

## Steps

1. Ask which buckets the user owns and which are meant to be public, such as website images.
2. Check every route to access: account-wide public blocking, bucket policy, older access lists, shared links and a CDN in front.
3. Separate three questions: can strangers **list** the files, **read** them or **write** them? Public writing is urgent.
4. Look at file names and types to judge sensitivity. Do not open private contents unless needed and permitted.
5. Propose a change and a way to verify it while signed out.

## Read-only checks for AWS

```
aws s3api get-public-access-block --bucket <name>
aws s3api get-bucket-policy-status --bucket <name>
aws s3api get-bucket-acl --bucket <name>
```

An error saying that a configuration does not exist is information too. Look up its meaning.

## Safer designs

- Keep the bucket private and serve a public website through a CDN.
- Share private files with short-lived signed links.
- Keep public and private files in separate buckets.
- Turn on versioning if accidental deletion matters.

## If private files were exposed

Close access, save the configuration and logs, and work out which files were reachable and for how long. Replace any keys found inside. Access logs may not have been on, so the absence of logs is not proof that nobody looked.

## Rules

- Check only storage the user controls. Do not search for other people's buckets.
- Warn before closing access that a live website may depend on.
