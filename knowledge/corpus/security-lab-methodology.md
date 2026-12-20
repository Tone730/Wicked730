# Security lab methodology (own systems / lab / CTF / defense)

## Enumeration order
1. Scope + permission first: only systems Rafael owns or is authorized to test.
2. Passive recon: DNS records, cert transparency, headers, tech fingerprint, public docs.
3. Active discovery: host/service enumeration (nmap safe scripts), version detection.
4. Service deep-dive: SMB/LDAP/SNMP/DNS/HTTP enumeration, directory discovery on own sites.
5. Vulnerability mapping: CVE/CWE/CVSS + EPSS + CISA KEV for found versions; prioritize by exploitability + exposure.
6. Document: findings with evidence, severity, remediation; retest after fixes.

## Reverse engineering workflow
Triage (file type, hashes, entropy, strings, packer signs) → static analysis
(headers, imports/exports, disassembly, decompiler) → dynamic analysis in a
sandbox VM (behavior, network, filesystem) → IOC extraction → YARA/capa
rules → report. Tools: Ghidra, radare2/rizin, jadx, ILSpy, binwalk, YARA,
capa, Volatility, Frida, tshark.

## Defensive pairing
Every offensive concept is learned with its detection: Sigma/YARA rules,
log sources, hardening steps, ATT&CK mapping. Goal: Rafael's systems get
harder to attack, and lab/CTF skill grows.

## Reporting
- Finding format: title, affected asset, evidence, impact, CVSS/EPSS/KEV context, fix, retest result.
- Severity by exploitability + exposure, not scanner output alone; false positives marked with reason.
- Lab hygiene: isolated VLAN/VM snapshots, synthetic data, scope written down before active testing.
