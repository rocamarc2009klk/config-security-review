---
name: network-capture-review
description: Reviews a pcap or pcapng network capture the user is allowed to inspect, summarising hosts, protocols, DNS and unusual connections. Use when someone shares a Wireshark capture or asks what a device is talking to.
---

# Network capture review

Explain what the traffic shows without exposing more private content than needed.

## Steps

1. Confirm that the user owns the network or has permission, and ask what prompted the capture.
2. If `tshark` is installed, begin with an overview:

   ```
   tshark -r capture.pcapng -q -z io,phs
   tshark -r capture.pcapng -q -z conv,ip
   tshark -r capture.pcapng -Y "dns.flags.response == 0" -T fields -e dns.qry.name
   tshark -r capture.pcapng -Y "tls.handshake.type == 1" -T fields -e ip.dst -e tls.handshake.extensions_server_name
   ```

3. Identify local devices, the most active conversations and the time range.
4. Look closer at contacts that repeat at regular intervals, unusual volumes sent out, many connections to different ports, failed DNS lookups and passwords sent without encryption.
5. Look for an ordinary explanation, such as updates, cloud sync, telemetry or a printer searching the network.

## Report

State what was captured and for how long, what is normal, what is unexplained with packet numbers, and the next check. Include what encryption hides.

## Rules

- Captures can hold passwords, cookies and messages. Never print them. Say that they are present and recommend changing them.
- Regular contact with a server is not proof of malware.
- Do not connect to addresses found in the capture.
- Suggest a smaller, filtered capture if the file is very large.
