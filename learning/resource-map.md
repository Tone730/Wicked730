# Resource map — every AbyssCode tool/resource → what Wicked730 learns

Coverage matrix proving nothing is missed. Channels/kinds are defined in
`event-taxonomy.json`; events validate against `event.schema.json`.
Status key: **live** = hook exists in merged AbyssCode, **queued** = feature
in PR stack D–AG, hook lands with it, **planned** = design here, wiring in
Model Foundry round. Learning is toggleable per channel, local-first.

| Resource (AbyssCode) | Channel | Event kinds | Skill it builds | Status |
|---|---|---|---|---|
| Chat, any model | chat / shadow-chat | qa-pair, lesson, correction | all | live |
| Council / debate / judge | council | preference, disagreement, lesson | judgment, reasoning | queued (L) |
| Model switching + handoff briefs | chat | decision, lesson | context portability | queued (L) |
| Editor (Monaco) + AI autocomplete | code | trace, pattern, preference | coding, next-edit | queued (H) |
| Code review mode | code | correction, lesson | review | queued (H) |
| Checkpoints / diff accept-revert | code | preference, error-fix | coding judgment | live (#14) |
| Git panel + GitHub tools | git | decision, error-fix, trace | git, PR workflow | live |
| Terminal panel | terminal | error-fix, trace | shell, debugging | live (#14) |
| Test runner / CI outcomes | test-result | error-fix, lesson | verification | queued (F) |
| Dev server + preview + console | browser | error-fix, trace | web dev, debugging | queued (D) |
| Browser agent / Playwright | browser | trace, pattern | web automation | queued (R) |
| Codebase index / semantic search | code | knowledge, pattern | codebase navigation | queued (D) |
| Project rules (AGENTS.md etc.) | document | decision, preference | project conventions | live (#13) |
| Obsidian vault (ingest/RAG/graph) | vault | knowledge, lesson, decision | memory, research | live (#11) + W |
| Memory layers / learning dashboard | vault | lesson, correction | self-knowledge | queued (V) |
| Desktop Commander tools (fs/process/system/clipboard/screenshot) | tool-trace / image | trace, error-fix, caption | desktop automation | queued (G) |
| Screen control / macro recorder | tool-trace / image | trace, pattern | UI automation | live (#4) + R |
| OSINT suite (DNS/WHOIS/IP/certs/Wayback) | osint | knowledge, trace, lesson | OSINT, DNS/ISP | queued (N) |
| Network intel (ASN/BGP/SSL/headers/speed) | osint | knowledge, error-fix | networking | queued (N) |
| RE suite (binary panel, Ghidra/radare2/jadx/ILSpy/YARA/capa/Volatility/Frida) | re | trace, lesson, knowledge | reverse engineering | queued (O) |
| Enumeration suite (nmap, service enum, ffuf, nikto, checklists) | re | trace, lesson | enumeration (lab) | queued (O) |
| CVE/vuln intel (NVD/KEV/EPSS/OSV, Nuclei/Trivy/ZAP, SBOM) | cve | knowledge, decision, lesson | vuln research, patching | queued (P) |
| Offensive-knowledge lab (shells/payload concepts, detection) | re | knowledge, lesson | detection engineering | queued (Q) |
| Security scan (secrets/SAST/deps) | cve | error-fix, lesson | secure coding | queued (H) |
| Database manager + queries | tool-trace | trace, pattern, error-fix | SQL, data modeling | queued (E) |
| API client / GraphQL / WS / MQTT | tool-trace | trace, pattern | APIs, protocols | queued (E/M) |
| Dev utilities (regex/JSON/JWT/cron/hash) | tool-trace | pattern | dev fluency | queued (E) |
| Design tools (Figma tokens, palettes, icons, fonts, screenshot-to-code) | design / image | pattern, caption, preference | UI/design | queued (M) |
| Image generation + editing | image | caption, preference, pattern | image craft | live (#12) + I/R |
| Media studio (audio/video/MIDI/shader/3D) | media / audio / video | trace, caption, transcript | media production | queued (R) |
| Game dev (Blender/Roblox/FiveM/Unity/Godot) | tool-trace | trace, lesson | game dev | live (#6) + R |
| Mobile dev (RN/Flutter/emulator) | tool-trace | trace, error-fix | mobile | queued (R) |
| Docker panel / SSH workspaces | terminal | trace, error-fix | DevOps | queued (H) |
| Connectors (Slack/Discord/Notion/Stripe/… catalog + builder) | connector | trace, pattern, decision | integrations | queued (G/Y) |
| Plugins (SDK, scaffolder, marketplace) | plugin | pattern, lesson, trace | extensibility | queued (G/U) |
| MCP servers/presets/registry + own MCP server | connector | trace, pattern | tool ecosystem | live (#7/#10) |
| Workflows (visual builder, scheduled tasks) | workflow | pattern, decision, trace | automation | queued (F/I) |
| Multi-agent parallel runs | council | preference, trace | delegation | live-ish (F) |
| Voice (dictation/TTS/real-time/meeting notes) | audio | transcript, lesson | voice, meetings | live (#13) + K/R |
| Research mode / RSS / web scrape | web | knowledge, lesson | research, citations | live (#9) + K |
| Documents/PDF/spreadsheet/OCR | document | knowledge, caption | doc intelligence | live (#5) + T |
| Productivity (calendar/tasks/notes/journal/email) | document | decision, preference | life OS, planning | queued (T) |
| Business (invoices/CRM/analytics/templates) | document | pattern, decision | business ops | queued (R) |
| System manager / privacy tools / forensics | tool-trace | trace, lesson | sysadmin, defense | queued (S) |
| RAG builder / vector DBs / prompt versioning | workflow | pattern, lesson | AI infra | queued (S) |
| Model manager / benchmarks / evals | test-result | lesson, disagreement | model judgment | queued (I/U) |
| Usage dashboard / costs | tool-trace | decision | cost routing | live (#13) |
| Templates gallery / scaffolds | code | pattern | project starts | queued (U) |
| Self-study (questions, weakness drills, sandbox practice) | self-study | lesson, error-fix, knowledge | all (curriculum) | this repo |
| Feedback (thumbs/edits/accept-reject) | feedback | preference, correction | Rafael alignment | live |
| Pictures anywhere (screenshots/photos/diagrams) | image | caption, knowledge | vision grounding | sidecar ready |
| Audio/video anywhere | audio / video | transcript, caption | media understanding | pipeline ready |

## Coverage proof
- Every merged AbyssCode feature (#2–#14) appears above with a channel.
- Every queued round (D–AG) appears above; hooks are specified in
  docs/abysscode-integration.md so they land with each feature, not after.
- Anything new added to AbyssCode must add a row here + taxonomy entry
  before merge (checklist in integration plan) — coverage can't silently rot.
- Growth metrics report events per channel; a channel at zero for 30 days
  while its feature is used = broken hook, flagged in the dashboard.
