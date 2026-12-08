# Completed features and implementation notes

## Implemented in the supplied prototype
1. **Project setup:** project type, optional project name, source request, and optional context.
2. **Source-backed extraction:** splits the supplied request into statement-level findings and retains the source sentence as an evidence snippet.
3. **Finding classification:** labels findings as Explicit, Inferred, Unknown, or Conflict candidate.
4. **Ambiguity cues:** flags selected vague terms such as “soon”, “premium”, “user-friendly”, “fast”, and “everything”.
5. **Missing-information prompts:** checks for common project dimensions including budget, timeline, audience, scope, platform, quality, assets, success criteria, approver, dependencies, maintenance, and privacy/security.
6. **Conservative conflict checks:** checks a small set of explicitly opposing patterns and labels them as possible conflicts requiring human review.
7. **Clarification workflow:** prioritised questions with editable answers and statuses (open, resolved, not applicable).
8. **Readiness gate:** separate starter checks for initial discussion, estimate preparation, and project commitment.
9. **Brief generation:** creates an editable brief containing original request, context, explicit statements, inferences, possible conflicts, decision status, and an agreement checklist.
10. **Exports:** download brief as text, copy, print, export project data as JSON, and optionally save project state in browser localStorage.
11. **Scope-change comparison:** compares later and original messages using exact sentence matching and labels additions, exact matches, and sentences not repeated.
12. **Responsive interface:** adapts to desktop and smaller screens.

## Technology and implementation
- HTML5: page structure and form controls.
- CSS3: responsive layout, component styling, colours, status indicators, and transitions.
- Vanilla JavaScript: state, rule evaluation, rendering, filtering, question handling, readiness logic, brief generation, and export actions.
- Browser APIs: localStorage, Blob, URL.createObjectURL, Clipboard API (when available), and window.print.
- No database, backend, external JavaScript dependency, hosted AI API, or account system is included in this prototype.

## Original plan versus delivered prototype
The original concept was an AI-assisted tool that could interpret vague project requests, identify ambiguity and missing details, generate clarification questions, and produce a clearer project brief.

The delivered implementation keeps that core workflow but narrows the intelligence layer to deterministic, explainable browser-side rules. This was chosen to make the prototype immediately runnable, self-contained, and transparent about why a finding appears. It avoids presenting unverified AI interpretations as facts.

### Changes and deferrals
- **AI semantic understanding:** deferred. The current implementation uses keyword and regular-expression rules.
- **Evidence traceability:** implemented at sentence level for explicit findings; page/paragraph-level document evidence is not yet supported.
- **Contradiction detection:** narrowed to a few conservative pattern pairs; general contradiction reasoning is not implemented.
- **Adaptive questions:** implemented as prioritised predefined prompts based on missing information, not dynamically generated semantic questions.
- **Readiness scoring:** implemented as a checklist gate for three decision types, not a statistically validated readiness score.
- **Scope change intelligence:** implemented as exact sentence comparison, not semantic change detection.
- **Document and image ingestion:** deferred; input is pasted text.
- **Collaboration, authentication, encrypted cloud sync:** deferred; optional save is local to the browser profile.

## Limitations and future improvements
1. Build a manually labelled test set of realistic client requests and evaluate precision, recall, false positives, and question usefulness.
2. Add PDF/DOCX/email parsing and retain page, paragraph, and line references.
3. Add a semantic language layer for paraphrase, negation, context, and contradiction candidates, always showing evidence and uncertainty.
4. Add versioned requirement records and semantic change detection.
5. Add domain-specific templates and configurable criticality rules.
6. Add secure collaboration and encrypted sync only after privacy and threat modelling.
7. Conduct usability tests with freelancers and clients before claiming time savings or accuracy rates.
