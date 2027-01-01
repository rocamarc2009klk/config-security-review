---
name: account-compromise-review
description: Reviews sign-in history and settings of a cloud or email account to work out whether someone else got in and what they could reach. Use when a login looks strange or an account may be compromised.
---

# Account compromise review

Establish whether access happened, remove it and measure the impact.

## Steps

1. Confirm that the account belongs to the user, or that they administer it with authority.
2. If someone may still be inside, secure it first from a trusted device: change the password, close all sessions and turn on two-step verification.
3. Review the sign-in log. For each unusual entry check whether it **succeeded**, plus the time, application, device and network.
4. Check the places attackers use to stay in:
   - Forwarding addresses and mail rules
   - Recovery email and phone
   - Connected applications and app passwords
   - New two-step verification methods, devices or passkeys
   - Delegated access and new administrators
5. Work out what was reachable, including other accounts that use this email to reset passwords.

## Reading the evidence

Locations based on IP addresses are approximate. VPNs, mobile networks and company offices can place a genuine login in another city. Failed attempts show that someone tried, not that they entered.

## Report

Separate **confirmed**, **likely** and **ruled out**. Add a timeline, the changes made and what remains to be done.

## Rules

- Never ask for the password or a verification code.
- Save a record of malicious rules before removing them.
- For a work account, involve the administrator before changing evidence.
- Changing the password does not always remove connected applications. Check them separately.
