# Reverse engineering, enumeration, CVE knowledge

## RE triage order (own/lab/CTF binaries)
1. Identify: file type/magic, hashes, entropy (packed?), signatures, timestamps.
2. Strings: ASCII + UTF-16, hunt URLs/IPs/paths/registry keys/format strings.
3. Structure: PE/ELF/Mach-O headers, sections, imports/exports, resources, TLS callbacks.
4. Static: Ghidra/radare2/Binary Ninja decompile, rename as you understand, xref from imports/strings.
5. Dynamic: sandbox VM only, debugger breakpoints on APIs of interest, Frida hooks, network capture.
6. Report: capabilities (capa), IOCs, YARA rule, detection ideas. Analysis/defense framing always.

## Enumeration methodology (own systems/lab)
- Passive first: DNS records, cert transparency, headers, robots/sitemap, tech fingerprint.
- Active: host discovery, port scan, service/version detection, safe scripts; record scope + permission.
- Service enum: SMB shares, LDAP, SNMP, HTTP directories (wordlists), TLS config.
- Map versions -> CVE/EPSS/KEV, rank by exposure + exploitability, fix, retest.
- Enumeration is mapping. Checklists beat memory; log everything with timestamps.

## CVE / vulnerability literacy
- CVE = ID; CVSS = severity score (base metrics: vector, complexity, privileges, impact); CWE = weakness class.
- EPSS = probability of exploitation in next 30 days; CISA KEV = known exploited, patch first.
- GHSA/OSV = ecosystem advisories tied to packages; SBOM (CycloneDX/SPDX) = inventory to match against them.
- Prioritize: KEV + high EPSS + internet-facing + reachable code path. A CVSS 9 in dead code < CVSS 6 on the login page.
- Verify fixes: rescan, regression test, note accepted-risk with expiry date.

## Detection engineering
- Sigma rules for log detection, YARA for files/memory, Suricata/Zeek for network.
- Reverse-shell detection: unusual egress, shell process parentage, interactive session patterns in logs.
- Every offensive concept learned pairs with its detection + mitigation (ATT&CK mapping).
