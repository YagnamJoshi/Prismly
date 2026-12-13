# Prismly Release 7.0 (Round 3 Final) — Trust & Reliability Update

Evidence-first project clarity and readiness, a standalone academic prototype.

**Project team:** Niddhi Agarwal · Yagnam Sanket Joshi · Siddhi Singh

## Start

Extract this ZIP. Open `index.html` in a modern browser. No server, account, API key or package installation is required to use the app. For predictable browser storage, serve the directory over localhost (Python: `python -m http.server 8000`) and open `http://localhost:8000/`. The standalone file uses browser-dependent file-origin storage. Export JSON backups regularly.

1. Choose a request type and enter the original request and optional context.
2. Review evidence and rule-based ambiguity/conflict candidates. Resolve or dismiss conflicts with a reason.
3. Answer relevant clarification questions, including custom questions.
4. Review checklist readiness for discussion, estimation or commitment. This is not independent approval.
5. Generate or edit the brief, compare updated wording, and manage the decision-linked roadmap. Export the brief, roadmap or project JSON. Import JSON using the header control.

## Development and tests

Requirements for development only: Node.js 18+ (22 used), Python 3, Playwright and Chromium.

```sh
python tests/qa_check.py
node tests/logic_regression.js
pip install playwright
playwright install chromium
python tests/browser_journey.py
python tests/final_ui.py
```

The browser test normally serves the app over HTTP and tests localStorage across a real browser restart. A `PRISMLY_SHIM=1` environment variable selects the explicitly qualified in-memory storage test. `CHROMIUM_EXECUTABLE` optionally selects an installed Chromium binary. See `docs/TESTING.md` and `docs/test-results/` for actual results.

## Limitations

This release is deterministic rule-based software, not semantic AI. Detection remains approximate, and passing a readiness checklist does not verify the truth or sufficiency of stakeholder agreements. JSON import is schema-checked but is not authenticated or encrypted. Storage and downloads are plaintext. Use non-sensitive data on shared devices. Concurrent-tab protection is best-effort, not transactional. One active project is supported. No multi-user collaboration, document ingestion, general dependency graph, cloud sync, or semantic change impact exists. More work is needed for specialist domains, accessibility, security review and production deployment.

See `RELEASE_NOTES.md`, `docs/PRODUCT_REPORT.md`, and `docs/FINAL_HANDOFF.md`.

## Round 3 final additions
Developed by Team 1272250903 — Niddhi Agarwal, Yagnam Sanket Joshi, Siddhi Singh.

- Persistent Light, Dark and System appearance modes; system mode responds to OS changes.
- First-use guide, prioritized questions, live decision counts, cue-to-question navigation.
- Personal planning estimates have a distinct checklist: spending, approver and the third personal prompt are optional at estimate level, not at commitment.
- Editable/removable custom roadmap tasks, automatic progress display, metadata and backup restoration.
- Clear/reset checks for concurrent storage changes.

Current verification: static QA passed; 20 logic assertions passed; 50 focused Chromium assertions passed using simulated storage. The expanded full journey reached 39 passing assertions before stalling during the export/import portion; it did not complete. Earlier Release 6.1 logs are historical, not final-version evidence. Real-origin browser restart, independent user testing, clipboard/print and hosted deployment remain unverified. No published URLs or event-window eligibility are asserted.

## Deployment
Copy these files into your existing repository. Enable GitHub Pages from the branch containing `index.html` at its root. Open the published address in a private window. See `SUBMISSION_CHECKLIST.md` for final live checks.
