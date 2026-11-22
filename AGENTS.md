# PREVEX HMI development rules

- Manufacturer PDFs in `Docs/` are authoritative; record uncertainty in `Docs/VERIFICATION.md`.
- On 2026-11-14 the user reported manufacturer confirmation that registers/commands are consistent across firmware revisions within each series and instructed firmware-independent capabilities. Functional selections are Auto Detect/LEL/BTU/FID, with internal650/670/690/700 definitions. This supersedes earlier firmware-version minimums and the special4.81 eligibility exception. Firmware remains informational. Preserve model/series limits, identity/role/confirmation/lock/busy/readback/audit/no-retry rules and all manufacturer write prohibitions.700/BTU/FID physical writes remain unvalidated. Do not execute real writes during development/testing.
- The user explicitly authorized read-only connections on all available serial ports on 2026-10-24; normal Connect/Test Connection require no additional authorization prompt. Open only the selected enumerated port, not every port. Default physical transports remain read-only.
- The user subsequently approved expanding physical controls for manufacturer-validated firmware: documented register8 Acknowledge/Reset, ZERO/SPAN/FULL CAL, ZERO/SPAN/FULL TEST, SAVE ALL and LOCK/UNLOCK, with role checks, explicit per-command confirmation, fresh matching identity and applicable lock/busy checks. Do not execute real commands during agent development/testing. The user explicitly instructed that recognized 670 firmware4.81 use the 5.12 register/command map and released the documented operating commands on 2026-10-24. This is a user-approved compatibility assumption, not manufacturer or hardware validation. Retain roles, confirmation, lock/busy/identity checks and no automatic retries. Do not execute real commands during development/testing.700 physical controls remain unvalidated. No generic register-write bypass.
- The user specifically authorized calibration/test writes during analyzer fault states on 2026-10-24. Do not block these commands solely because STATUS reports a fault; keep the fault visible and include it in confirmation/audit. Firmware compatibility, controller locks, role/confirmation, busy/pending checks and no ambiguous retries still apply. An unchanged pre-existing fault is not execution evidence.
- On 2026-10-26 the user explicitly approved enabling real670 adjustments for CAL TIME28, SPAN temperature56, WARNING5, DANGER6 and Warning/Danger/Fault/Horn LATCHES17, including the existing4.81 map assumption, for signed-in Operator/Administrator users. Require per-change confirmation, fresh matching identity/old value/status/lock checks, range/alarm-order validation, serialized pacing, readback/audit and no ambiguous retries. Guest/Viewer remain read-only. FAILSAFE and all other prohibited writes remain blocked;700/BTU/FID physical adjustments remain unvalidated. Do not execute real commands during agent development/testing.
- Never use address zero, broadcast commands, Cold Start, internal commands, or registers prohibited for Modbus writes.
- One serialized transaction owner per shared bus. Apply bus-wide traffic limits and bounded per-device backoff.
- Keep GUI work on the Qt thread and serial I/O off it. Mark stale/offline measurements explicitly.
- Simulated tests do not establish hardware compatibility.
- Update PROGRESS.md with test evidence and outstanding work. Commit meaningful milestones.
- Install dependencies in the local virtual environment only. Do not install system software or alter Windows security settings.

## graphify

This project has a knowledge graph at graphify-out/ with god nodes, community structure, and cross-file relationships.

When the user types `/graphify`, use the installed graphify skill or instructions before doing anything else.

Rules:
- When graphify-out/graph.json exists, run `graphify query "<question>"` before your first grep, search or source-file read for a codebase question, and put this rule in every subagent prompt that explores code. Read raw files only for lines the graph or an earlier read already located. Use `graphify path "<A>" "<B>"` for relationships and `graphify explain "<concept>"` for focused concepts. When the answer is under a Markdown heading, `graphify section "<heading>"` prints that section's text, so the .md need not be opened. These return a scoped subgraph, usually much smaller than GRAPH_REPORT.md or raw grep output.
- Dirty graphify-out/ files are expected after hooks or incremental updates; dirty graph files are not a reason to skip graphify. Only skip graphify if the task is about stale or incorrect graph output, or the user explicitly says not to use it.
- If graphify-out/wiki/index.md exists, use it for broad navigation instead of raw source browsing.
- Read graphify-out/GRAPH_REPORT.md only for broad architecture review or when query/path/explain do not surface enough context.
- After modifying code, run `graphify update .` to keep the graph current (AST-only, no API cost).
- A committed graphify-out/graph.json is rewritten whole on every build, so a large diff to it in a pull request is expected. Do not flag it as churn or suggest skipping the graph rebuild or its hooks.
