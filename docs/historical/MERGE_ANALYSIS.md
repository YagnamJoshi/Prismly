# Release 6 merge analysis: Release 5 vs Claude

## Decision summary

Release 5 remains the base. The independent Release 4 review identified trust-critical failures in readiness, editing and state retention. Release 5 contains explicit mechanisms for those issues. Claude's version is useful as an alternate implementation and test idea, but its simpler gate logic is not a safer replacement.

## Comparison of implementation choices

| Area | Release 5 base | Claude alternative | Release 6 decision |
|---|---|---|---|
| Readiness | Stable question IDs; explicit answer/reason checks | Generic closed-state check | Retain Release 5 |
| Conflict gate | Separate review state; reviewed conflicts no longer block | Conflict finding must be removed | Retain Release 5 |
| Brief editing | Persisted edit flag and confirmation before regeneration | Edit protection | Retain Release 5 |
| Re-analysis | Same-source preservation; changed-source confirmation | Confirmation but less complete state handling | Retain Release 5 |
| Evidence provenance | User additions/edits separated from original source evidence | Similar separation in brief | Retain Release 5 |
| Type-specific intake | Three prompts for all nine types; generic rules still sometimes irrelevant | Skip platform/maintenance for selected types; only two prompts for seven types | Port skip-rule idea; retain three Release 5 prompts |
| Roadmap | Decision-derived tasks, owner/date metadata and persisted state | Five fixed stage titles | Retain Release 5 |
| Restore validation | Validates requirements/questions and supports v4 migration | Basic validation | Retain Release 5 |
| Testing | Detailed browser journey suite | Additional regression probes | Extend Release 5 browser journey with domain-filtering assertions |

## Domain filtering now in Release 6

- Personal / life admin: suppress generic Platform and Maintenance rule questions.
- Event: suppress generic Platform and Maintenance rule questions.
- Research / academic, Business service, Marketing / campaign, Operations / process and Design / creative: suppress generic Maintenance rule questions.
- Website / software and Other retain the general rule set.
- All nine types retain their three tailored mode questions.

## Verification caveat

Static QA and JavaScript syntax checks passed in this environment. The browser test could not be run because Playwright's Chromium executable is not installed. The browser test file is a test plan executable on a machine with Playwright and Chromium; it is not evidence of a browser pass here.
