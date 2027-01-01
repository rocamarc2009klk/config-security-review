---
name: cloud-logging-check
description: Checks whether cloud accounts keep the logs and alerts needed to detect and investigate an incident. Use when someone sets up AWS, Azure or Google Cloud, or cannot tell who made a change.
---

# Cloud logging check

Make sure the basic questions could be answered tomorrow, at a cost the user understands.

## Steps

1. Ask which provider, accounts and regions they use, and what matters most.
2. Test the logs with questions:
   - Who signed in as an administrator last week?
   - Who changed this firewall rule?
   - Who created this key?
   - Who read this sensitive file?
3. Check what is recorded, for how long and who can delete it. Look at all accounts and regions, including unused ones.
4. Fill the most important gaps first.

## Main sources

| Purpose | AWS | Azure | Google Cloud |
| --- | --- | --- | --- |
| Administration | CloudTrail | Activity Log | Cloud Audit Logs |
| Sign-ins | CloudTrail, IAM Identity Center | Entra sign-in logs | Google Workspace or Cloud Identity logs |
| Network | VPC Flow Logs | Virtual network flow logs | VPC Flow Logs |

Reads of stored data are often not recorded by default and can add cost. Names and defaults change, so check the provider's documentation.

## First alerts

- Use of the main or root account
- New administrator or permanent access key
- Logging turned off
- Storage made public
- Login without two-step verification
- Unexpected spending

## Protection

Send copies to a separate account with limited access. Set retention, protect against deletion and check the cost after a few days.

## Report

Give a table with question, answerable or not, missing source, estimated effort and priority. Test at least one alert.

## Rules

- Ask before turning on paid services.
- An alert nobody receives is not a protection. Name a person and a channel.
