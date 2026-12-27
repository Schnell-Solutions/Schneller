---
title: "SafeNet Corp Audit"
client: "SafeNet Insurance"
service: networking-security-it-infrastructure
year: 2024
order: 9
accent: "#B8323A"
art: segments
summary: "A security assessment, network redesign and backup review that prepared an insurance company for its ISO 27001 certification audit."
specs:
  Assessment: "Network and access review with security testing"
  Standard: "ISO 27001"
  Network equipment: "Cisco Meraki"
  Duration: "3 weeks"
outcomes:
  - figure: "ISO 27001"
    text: "SafeNet Insurance passed its ISO 27001 certification audit with no non-conformities."
---

## Challenge

SafeNet Insurance handles policyholder records, claims documents and payment information across its head office and two branch offices. The company was preparing for ISO 27001 certification and asked for an independent review before the external audit. Staff and visitors shared the same office Wi-Fi, several former employees still had active accounts, and remote access to internal systems relied on shared passwords. Backups ran nightly to a drive in the server room, but nobody had tested whether the files could be restored.

## Solution

Over two weeks, we reviewed the network configuration, user accounts, servers and remote access arrangements, and carried out controlled testing to confirm which weaknesses could be exploited. The review identified 14 issues that needed urgent attention. We separated staff, guest and server traffic onto different network segments, replaced shared remote access with individual accounts protected by multi-factor authentication, and removed accounts that were no longer in use. Firewall rules were tightened using the existing Cisco Meraki equipment. We moved a copy of the backups to off-site storage and ran a restore test with the IT team. We also documented access control procedures and ran a short awareness session for staff on recognising suspicious emails.

## Result

SafeNet Insurance passed its ISO 27001 certification audit with no non-conformities. The IT team now reviews user accounts every month and runs a restore test from the backups each quarter.
