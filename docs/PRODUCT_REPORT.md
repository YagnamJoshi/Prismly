# Prismly — Release 7.0 (Round 3 Final) product report

**Team:** Niddhi Agarwal, Yagnam Sanket Joshi, Siddhi Singh

## Purpose
Prismly helps users clarify incomplete requests before estimating or committing to a project. It separates supplied statements from interpretation, records clarification decisions, reviews readiness and produces a brief, comparison and task roadmap.

## Three commitments
1. Smart Assumption Radar: deterministic wording and conflict cues, context evidence, improved selected numeric and access patterns, documented human resolution/dismissal. Not semantic AI.
2. Universal Life Mode: nine request types, three tailored prompts per type, domain-aware filtering, high-impact tailored prompts, domain-specific samples, editable custom clarification questions. Not an adaptive specialist planning engine.
3. Interactive Roadmap: grouped decision-linked tasks, completion derived from question closure, conflict tasks, dependent approval/execution, owner/date metadata and export. Not a general project scheduling engine.

## Architecture and reliability
Standalone HTML/CSS/JavaScript, browser localStorage, JSON backup import/export, plain text exports. Provenance enforcement, stronger readiness conditions, stale brief notices and best-effort storage conflict handling. No backend or external AI requests. Data remains unencrypted; local processing is not a security guarantee.

## Verification and readiness
Static QA passed; 20 Node logic assertions and 50 focused qualified Chromium assertions passed. Direct HTTP navigation was blocked, so real browser restart persistence remains unverified. See TESTING.md. Suitable for academic prototype demonstration and further supervised evaluation, not production use.

## Future work
Complete the evidence-decision graph, semantic validation and change intelligence; improve adaptive interviews and domain-specific readiness; conduct real-user studies and formal security/accessibility testing before commercial deployment. See RELEASE_NOTES.md for outstanding work.

## Round 3 final additions
Developed by Team 1272250903 — Niddhi Agarwal, Yagnam Sanket Joshi, Siddhi Singh.

- Persistent Light, Dark and System appearance modes; system mode responds to OS changes.
- First-use guide, prioritized questions, live decision counts, cue-to-question navigation.
- Personal planning estimates have a distinct checklist: spending, approver and the third personal prompt are optional at estimate level, not at commitment.
- Editable/removable custom roadmap tasks, automatic progress display, metadata and backup restoration.
- Clear/reset checks for concurrent storage changes.

Current verification: static QA passed; 20 logic assertions passed; 50 focused Chromium assertions passed using simulated storage. The expanded full journey reached 39 passing assertions before stalling during the export/import portion; it did not complete. Earlier Release 6.1 logs are historical, not final-version evidence. Real-origin browser restart, independent user testing, clipboard/print and hosted deployment remain unverified. No published URLs or event-window eligibility are asserted.
