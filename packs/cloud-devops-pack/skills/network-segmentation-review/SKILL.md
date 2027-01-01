---
name: network-segmentation-review
description: Reviews cloud, office or lab network rules to limit what a compromised device could reach. Use when someone shares firewall rules, security groups or a network diagram, or asks how to separate systems.
---

# Network segmentation review

Ask one useful question: if this machine were compromised, what could it reach?

## Steps

1. List systems, their purpose, sensitivity and who administers them.
2. Draw the connections that are truly needed, with direction, port and reason.
3. Compare them with the current rules. Include IPv6, VPNs, peered networks and outgoing traffic.
4. Group systems by purpose and risk. Start with a few zones, because complicated designs are hard to maintain.
5. Propose rules, tests and an order of change.

## Common zones

- Public entry, such as a load balancer
- Applications
- Databases and backups
- Administration
- User devices
- Guests and connected home or office devices

## Problems to look for

- Administration or databases open to the internet
- Rules that allow every port between zones
- Temporary rules with no owner or end date
- Backups reachable with everyday administrator accounts
- Devices on the guest network that can reach internal systems
- Unrestricted outgoing traffic from sensitive servers

## Safe change

Save the current rules. Record traffic before blocking it, and include monthly tasks. Apply changes to one group first, keep another way in and schedule an automatic return to the old rules if remote access could be lost.

## Report

Give a zone matrix, risky routes, proposed rules with reasons, connection tests and the steps to go back.

## Rules

- Test only networks the user administers.
- VLANs separate traffic only when rules between them enforce it.
- Do not apply changes without approval and a recovery route.
