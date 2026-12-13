<div align="center">

# Prismly

### Clarity before commitment.

**An evidence-first project clarity, requirement discovery and decision-readiness platform.**

Transform incomplete requests into structured requirements, actionable decisions, traceable project briefs and interactive roadmaps.

Developed by **Team 1272250903**

![Release](https://img.shields.io/badge/Release-7.0.0-6555DB?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Round%203%20Final-success?style=for-the-badge)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)

![Local First](https://img.shields.io/badge/Architecture-Local%20First-6555DB?style=flat-square)
![Privacy](https://img.shields.io/badge/Processing-On%20Device-16845E?style=flat-square)
![Dependencies](https://img.shields.io/badge/Runtime%20Dependencies-0-success?style=flat-square)
![Themes](https://img.shields.io/badge/Themes-Light%20%7C%20Dark%20%7C%20System-blue?style=flat-square)
![Domains](https://img.shields.io/badge/Supported%20Domains-9-orange?style=flat-square)

[**Launch Prismly**](https://yagnamjoshi.github.io/Prismly/)
&nbsp;·&nbsp;
[Download Report](./Prismly_Final_Project_Submission_Report.pdf)
&nbsp;·&nbsp;
[Releases](https://github.com/YagnamJoshi/Prismly/releases)
&nbsp;·&nbsp;
[Report an Issue](https://github.com/YagnamJoshi/Prismly/issues)

</div>

---

## Table of Contents

- [About Prismly](#about-prismly)
- [The Problem](#the-problem)
- [Our Solution](#our-solution)
- [Core Features](#core-features)
- [Round 3 Improvements](#round-3-improvements)
- [Universal Life Mode](#universal-life-mode)
- [Application Workflow](#application-workflow)
- [Technology Stack](#technology-stack)
- [System Architecture](#system-architecture)
- [Getting Started](#getting-started)
- [Testing and Quality Assurance](#testing-and-quality-assurance)
- [Security and Privacy](#security-and-privacy)
- [Project Structure](#project-structure)
- [Product Differentiation](#product-differentiation)
- [Known Limitations](#known-limitations)
- [Product Roadmap](#product-roadmap)
- [Documentation](#documentation)
- [Development Team](#development-team)

---

## About Prismly

Prismly is a lightweight, evidence-first project clarity and readiness
application designed to help individuals and teams understand what they
are committing to before work begins.

Projects often originate from incomplete conversations, informal
messages, vague instructions or poorly defined expectations.

Prismly transforms these inputs into a structured workflow that helps
users identify:

- What has explicitly been stated.
- What has been inferred.
- What remains unknown.
- Where requirements may conflict.
- Which decisions need clarification.
- Whether sufficient information exists for estimation or commitment.
- What actions should happen next.

Unlike conventional task-management applications, Prismly focuses on
the decisions that must be made before tasks are executed.

It operates directly in the browser using deterministic analysis,
without requiring an external AI service, backend, account or API key.

> Evidence before assumptions. Decisions before commitments.

---

## The Problem

Projects frequently encounter difficulties before implementation even
begins.

An apparently simple request may conceal several unresolved decisions.

For example:

> We need a modern website with payment integration, delivered ASAP,
> within a reasonable budget.

This request leaves several important questions unanswered:

- What does modern mean?
- Which payment methods are required?
- What is the actual budget?
- What is the delivery deadline?
- Who approves the final product?
- What defines successful completion?
- Which features are outside the agreed scope?
- Who maintains the website after delivery?

Starting implementation without resolving these questions can lead to:

- Scope creep.
- Incorrect estimates.
- Conflicting expectations.
- Missed deadlines.
- Unexpected expenses.
- Repeated revisions.
- Poor communication.
- Disputes between stakeholders.

Traditional project-management tools help organize work after the
requirements have been established.

Prismly addresses the earlier stage: understanding and clarifying the
work itself.

---

## Our Solution

Prismly introduces a structured, evidence-led approach to project
definition.

| Challenge | Prismly's Approach |
|---|---|
| Vague requests | Structured source analysis |
| Hidden assumptions | Smart Assumption Radar |
| Missing requirements | Clarification questions |
| Conflicting instructions | Conflict candidates and reasoned review |
| Different project categories | Universal Life Mode |
| Premature commitments | Readiness gates |
| Unclear documentation | Editable traceable project briefs |
| Changing requirements | Scope comparison |
| Unclear next steps | Interactive Roadmap |
| Privacy concerns | Local-first browser processing |
| Lost project information | Local persistence and JSON backups |

The objective is not to replace human judgment.

Prismly helps users make better-informed decisions by making
uncertainty visible and actionable.

---

## Core Features

### 1. Intelligent Request Intake

Capture the original project request without losing its context.

- Nine supported project categories.
- Optional project title.
- Original request input.
- Separate additional context.
- Domain-specific sample projects.
- Input validation.
- Clear and reset controls.
- Protection against accidental loss during re-analysis.

Keeping the original request separate from additional context helps
maintain a clearer distinction between source information and
subsequent interpretations.

---

### 2. Evidence and Requirement Classification

Prismly organizes extracted findings into understandable evidence
categories.

| Classification | Meaning |
|---|---|
| Explicit | Information directly supported by original source wording |
| Inferred | A possible interpretation requiring human confirmation |
| Unknown | Information that has not yet been established |
| Conflict | A possible contradiction requiring investigation |
| User-edited | Information manually added or modified by the user |

Additional capabilities include:

- Source evidence snippets.
- Editable findings.
- Finding filters.
- Requirement counters.
- Custom requirements.
- Evidence provenance labels.
- Protection against incorrectly classifying edited content as original evidence.

This approach makes the analysis more transparent than an unexplained
generated requirements list.

---

### 3. Smart Assumption Radar

The Smart Assumption Radar highlights selected ambiguity patterns and
potential contradictions within a project request.

Examples of wording that may require clarification include:

- ASAP.
- Modern.
- User-friendly.
- Fast.
- Premium.
- Everything.
- High quality.
- And more.

The Radar uses deterministic rules to identify selected uncertainty
patterns involving:

- Budget expectations.
- Delivery timelines.
- Authentication requirements.
- Connectivity expectations.
- Performance expectations.
- Subjective quality.
- Open-ended project scope.

The Radar supports:

- Source-associated ambiguity cues.
- Potential conflict identification.
- Additional context analysis.
- Selected currency-aware comparisons.
- Selected duration normalization.
- Reasoned conflict resolution and dismissal.
- Navigation from recognized cues to related clarification questions.

Detected issues are presented as candidates for human review rather
than automatically established facts.

**The Radar is a rule-based analysis system, not a semantic AI model.**

---

### 4. Universal Life Mode

Prismly is designed to support more than software-development projects.

Universal Life Mode provides tailored discovery prompts across nine
different project categories.

Each domain introduces specialized questions while filtering selected
generic questions that may not be relevant.

Capabilities include:

- Domain-aware clarification prompts.
- Domain-specific sample requests.
- Relevant question filtering.
- Editable custom questions.
- Prioritized clarification.
- Live decision counts.
- Tailored personal-planning estimation conditions.

This allows Prismly to support academic, professional, creative,
operational and personal planning scenarios through a common workflow.

---

### 5. Clarification and Decision Management

Convert unanswered questions into reviewable project decisions.

Users can:

- Answer clarification questions.
- Leave decisions unresolved.
- Mark questions as not applicable.
- Provide reasons for not-applicable decisions.
- Create custom questions.
- Edit custom clarification questions.
- Review critical and noncritical decisions.
- Reopen previously resolved decisions.

Stable identifiers help maintain question state across supported
application operations.

Prismly also rejects selected meaningless or placeholder answers from
being treated as completed critical decisions.

---

### 6. Commitment Readiness Gates

Prismly evaluates readiness according to the user's intended action.

| Readiness Level | Purpose |
|---|---|
| Discussion | Determine whether enough information exists to begin a conversation |
| Estimation | Review whether required decisions support an initial estimate |
| Commitment | Review whether important decisions have been addressed before agreement |

The readiness mechanism considers selected factors such as:

- Project deliverables.
- Scope boundaries.
- Budget.
- Timeline.
- Acceptance criteria.
- Approval responsibilities.
- Change approval.
- Critical unresolved questions.
- Unresolved conflict candidates.

Readiness results are checklist-based indicators.

They do not independently verify stakeholder agreements, guarantee
project success or replace professional approval.

---

### 7. Traceable Project Brief

Generate a structured project brief from reviewed findings and
clarification decisions.

The brief can include:

- Project overview.
- Original request.
- Additional context.
- Source-supported findings.
- Inferences.
- User-created requirements.
- Unresolved questions.
- Recorded decisions.
- Conflict information.
- Readiness information.

Users can:

- Edit the generated brief.
- Preserve manual changes.
- Download the brief as a text file.
- Copy the brief.
- Print the brief.
- Save the project locally.

Prismly includes safeguards against silently replacing manually edited
brief content and warns when preserved content may become outdated.

---

### 8. Scope Change Comparison

Compare original request wording with a revised project request.

The comparison helps users identify:

- Added statements.
- Removed statements.
- Retained statements.
- Potential changes in project expectations.

The comparison uses normalized sentence and phrase matching, with
support for selected Unicode and technical punctuation cases.

It is designed to make wording changes visible, not to perform full
semantic change-impact analysis.

---

### 9. Interactive Roadmap

Convert unresolved decisions into practical next steps.

The roadmap connects project preparation with the clarification
workflow.

Implemented capabilities include:

- Decision-derived task generation.
- Conflict-resolution tasks.
- Decision-linked completion.
- Basic task dependencies.
- Completion checkboxes.
- Task owners.
- Target dates.
- Progress tracking.
- Custom roadmap tasks.
- Custom task editing and removal.
- Roadmap refresh.
- Roadmap export.
- Local progress persistence.
- Backup restoration.

Decision-linked tasks are designed to reflect changes in the
underlying clarification state rather than relying entirely on
independent manual checkboxes.

---

### 10. Project Persistence and Backup

Prismly saves project information using browser localStorage when
storage is available.

Features include:

- Local project persistence.
- JSON project export.
- JSON project import.
- Saved-state validation.
- Supported legacy state migration.
- Project restoration.
- Storage availability feedback.
- Clear and reset functionality.
- Best-effort concurrent-tab protection.

Users are encouraged to export project backups regularly.

The current release supports one active project workspace.

---

### 11. Adaptive Appearance

Prismly includes three appearance modes.

| Theme | Description |
|---|---|
| Light | Clean, bright interface |
| Dark | Dark surfaces and adjusted interface colors |
| System | Automatically follows the operating system appearance |

Additional interface capabilities include:

- Persistent theme preferences.
- Responsive layouts.
- Mobile-friendly controls.
- Keyboard focus indicators.
- Reduced-motion preference support.
- First-time user guidance.
- Consistent status indicators.
- Structured workflow navigation.

---

## Round 3 Improvements

Release 7.0 focuses on completing the three improvements committed
during Round 2, strengthening reliability and improving independent
usability.

### Commitment 1 — Smart Assumption Radar

**Implemented improvements:**

- Rule-based ambiguity detection.
- Source-associated evidence.
- Selected conflict detection.
- Additional context analysis.
- Improved handling of selected numerical conflicts.
- Reason-required conflict resolution.
- Protection against unsupported evidence classification.
- Direct navigation to related clarification questions.

**Outcome:** A more actionable uncertainty-review workflow.

### Commitment 2 — Universal Life Mode

**Implemented improvements:**

- Nine supported project domains.
- Twenty-seven predefined domain-specific prompts.
- Domain-aware generic question filtering.
- Domain-specific sample projects.
- Editable custom questions.
- Prioritized clarification.
- Live decision counts.
- Tailored personal-planning estimation conditions.

**Outcome:** A broader project discovery workflow that is not limited
to software-development requirements.

### Commitment 3 — Interactive Roadmap

**Implemented improvements:**

- Automatically generated task groups.
- Decision-linked completion.
- Conflict-resolution tasks.
- Basic dependency conditions.
- Task ownership.
- Target dates.
- Editable custom tasks.
- Custom task removal.
- Progress tracking.
- Roadmap export.
- Local persistence and backup restoration.

**Outcome:** A practical transition from project clarification to
actionable project preparation.

### Additional Release Improvements

| Area | Improvement |
|---|---|
| Trust | Stronger evidence provenance |
| Reliability | Improved readiness validation |
| Recovery | Validated JSON import and export |
| Appearance | Light, Dark and System themes |
| Usability | First-time guidance |
| Accessibility | Improved keyboard focus and reduced motion |
| Mobile | Responsive controls and layout refinements |
| Documentation | Updated product report and technical documentation |
| Testing | Expanded logic and browser regression coverage |

---

## Universal Life Mode

Prismly currently supports the following nine categories.

| Domain | Example Applications |
|---|---|
| Website / Software | Websites, applications, digital products |
| Design / Creative | Branding, graphics, creative projects |
| Business Service | Freelance services, consulting, client work |
| Event | Conferences, college events, personal celebrations |
| Research / Academic | Research projects, assignments, academic planning |
| Marketing / Campaign | Campaign planning, content and promotion |
| Operations / Process | Workflow improvement, service processes |
| Personal / Life Admin | Personal goals, administrative tasks, planning |
| Other | Requests that do not fit predefined categories |

Universal Life Mode provides structured discovery guidance.

It does not replace specialist professional advice in regulated,
medical, legal or financial domains.

---

## Application Workflow

Prismly follows a five-stage workflow.

```mermaid
flowchart TD
    A["1. Source Request"] --> B["2. Evidence Review"]
    B --> C["3. Resolve Decisions"]
    C --> D["4. Readiness Gate"]
    D --> E["5. Brief and Changes"]

    B --> F["Smart Assumption Radar"]
    F --> C

    C --> G["Unresolved Decisions"]
    G --> H["Interactive Roadmap"]

    E --> I["Traceable Project Brief"]
    E --> J["Scope Comparison"]
    E --> H

    H --> K["Export and Backup"]
    I --> K
    J --> K
```

### Stage 1 — Source Request

Select a project category, enter the original request and provide
optional context.

### Stage 2 — Evidence Review

Review extracted findings, uncertainty cues, source evidence and
possible contradictions.

### Stage 3 — Resolve Decisions

Answer clarification questions, add custom questions and resolve
important uncertainties.

### Stage 4 — Readiness Gate

Review the project against discussion, estimation or commitment
checklists.

### Stage 5 — Brief and Changes

Generate the project brief, compare revised requests, manage the
interactive roadmap and export project information.

---

## Technology Stack

<div align="center">

| Technology | Purpose |
|---|---|
| HTML5 | Application structure |
| CSS3 | Styling and responsive design |
| Vanilla JavaScript | Application logic and interaction |
| Regular Expressions | Deterministic text analysis |
| LocalStorage | Local project persistence |
| JSON | Project backup and restoration |
| Browser APIs | Downloads, clipboard and printing |
| Node.js | JavaScript regression testing |
| Python | Test automation |
| Playwright | Browser regression testing |
| Chromium | Browser test environment |
| Git | Version control |
| GitHub Pages | Static deployment |

</div>

### Architecture Philosophy

Prismly intentionally uses a lightweight technology stack.

- No frontend framework.
- No backend server required for normal usage.
- No cloud database.
- No mandatory account.
- No external AI API.
- No API keys.
- No runtime package installation.
- No external JavaScript libraries.

This reduces deployment complexity and allows the core application
to operate independently of external services.

---

## System Architecture

```mermaid
flowchart TD
    U["User"] --> UI["Browser Interface"]

    subgraph APP["Prismly Application"]
        UI --> INPUT["Request Intake"]
        INPUT --> ENGINE["Deterministic Analysis Engine"]

        ENGINE --> EVIDENCE["Evidence Classification"]
        ENGINE --> RADAR["Assumption Radar"]
        ENGINE --> DOMAIN["Domain Configuration"]

        EVIDENCE --> DECISION["Clarification and Decisions"]
        RADAR --> DECISION
        DOMAIN --> DECISION

        DECISION --> GATE["Readiness Engine"]
        DECISION --> ROADMAP["Roadmap Engine"]

        GATE --> BRIEF["Brief Generator"]
        INPUT --> COMPARE["Scope Comparison"]

        BRIEF --> STATE["Application State"]
        ROADMAP --> STATE
        COMPARE --> STATE
        DECISION --> STATE
    end

    STATE <--> STORAGE["Browser LocalStorage"]
    STATE <--> JSON["JSON Backup and Restore"]

    BRIEF --> OUTPUT["Text Export / Copy / Print"]
    ROADMAP --> EXPORT["Roadmap Export"]
```

### Application Layers

| Layer | Responsibility |
|---|---|
| Presentation | Forms, navigation, themes and responsive interface |
| Analysis | Sentence extraction and rule-based pattern detection |
| Evidence | Finding classification and source provenance |
| Domain | Category-specific clarification configuration |
| Decision | Question answers, statuses and conflict resolution |
| Readiness | Checklist evaluation |
| Roadmap | Task generation, dependencies and progress |
| Persistence | Local storage, validation and restoration |
| Export | Project JSON, brief and roadmap outputs |

The current release packages these components within a standalone
`index.html` application.

Future development may separate these responsibilities into independent
source modules while preserving the lightweight deployment model.

---

## Getting Started

### Option 1 — Use the Web Application

Open the published Prismly application:

**https://yagnamjoshi.github.io/Prismly/**

No account or installation is required.

### Option 2 — Clone the Repository

```bash
git clone https://github.com/YagnamJoshi/Prismly.git
cd Prismly
```

Open `index.html` in a modern web browser.

The application does not require a build process or package
installation.

### Option 3 — Download the Source

1. Open the GitHub repository.
2. Select **Code**.
3. Select **Download ZIP**.
4. Extract the downloaded archive.
5. Open `index.html`.

### Option 4 — Run a Local Development Server

For more predictable browser storage behavior, serve Prismly over
localhost.

Python 3 is required for this optional method.

```bash
python -m http.server 8000
```

On Windows, if the `python` command is unavailable:

```powershell
py -m http.server 8000
```

Open:

```text
http://localhost:8000/
```

Using a consistent HTTP origin is recommended over opening the HTML
file directly when testing persistence.

---

## Quick Start Guide

New to Prismly?

1. Open the application.
2. Select your project category.
3. Load a sample project or enter your own request.
4. Select **Analyse request**.
5. Review the extracted evidence and assumption cues.
6. Continue to clarification questions.
7. Resolve important decisions.
8. Review the readiness assessment.
9. Generate the project brief.
10. Create and update the interactive roadmap.
11. Export your project backup.

You can switch between Light, Dark and System appearance modes
according to your preference.

### Example Request

```text
We need an online store for a clothing brand.

The website should support product browsing, payment integration
and order management.

We want the design to look modern and premium.

The website should be delivered as soon as possible within a
reasonable budget.

Customers should be able to purchase products easily.
```

Prismly helps identify which parts of this request are explicitly
stated and which expectations require additional clarification.

---

## Testing and Quality Assurance

Testing is an important part of Prismly's development process.

The release includes static checks, deterministic logic regression
tests, focused browser tests and an expanded browser journey.

### Release 7.0 Verification Results

| Test Category | Result |
|---|---|
| HTML parsing | Passed |
| JavaScript syntax validation | Passed |
| Static QA checks | Passed |
| JavaScript logic regression | 20 assertions passed |
| Focused Chromium regression | 50 assertions passed |
| Expanded browser journey | Partial — 39 assertions passed before the run stalled |
| Light theme viewport checks | Passed in focused browser tests |
| Dark theme viewport checks | Passed in focused browser tests |
| Real-origin browser restart | Not independently verified |
| Full export/import browser journey | Incomplete |
| Physical mobile device testing | Not independently verified |
| Formal security audit | Not completed |
| Formal accessibility conformance | Not completed |

The focused browser tests used a simulated storage environment.

The expanded browser journey did not complete during the export/import
portion. Its partial results are not represented as a successful
full end-to-end test.

### Responsive Layout Coverage

Focused Chromium tests checked horizontal overflow at the following
viewport widths across all five workflow stages.

| Viewport Width | Light Theme | Dark Theme |
|---|---|---|
| 320px | Passed | Passed |
| 375px | Passed | Passed |
| 768px | Passed | Passed |
| 1280px | Passed | Passed |

These checks establish selected responsive layout behavior under the
test conditions, not comprehensive physical-device compatibility.

### Areas Covered by Regression Testing

- Source input validation.
- Evidence classification.
- Evidence provenance.
- Conflict handling.
- Readiness validation.
- Placeholder answer rejection.
- Domain-specific questions.
- Custom clarification questions.
- Roadmap generation.
- Decision-linked completion.
- Custom roadmap tasks.
- Theme switching.
- Responsive layout behavior.
- Saved-state handling.
- Selected backup and restoration logic.

### Run the Tests

Development testing requires:

- Python 3.
- Node.js 18 or newer.
- Playwright.
- Chromium.

Install the browser testing dependencies:

```bash
python -m pip install playwright
python -m playwright install chromium
```

Run the static quality checks:

```bash
python tests/qa_check.py
```

Run the JavaScript regression suite:

```bash
node tests/logic_regression.js
```

Run the expanded browser journey:

```bash
python tests/browser_journey.py
```

Run the focused final UI regression tests:

```bash
python tests/final_ui.py
```

### Optional Simulated Storage Testing

If the execution environment prevents normal HTTP browser navigation,
the supported simulated-storage mode can be used.

Windows PowerShell:

```powershell
$env:PRISMLY_SHIM = "1"

python tests/browser_journey.py
python tests/final_ui.py

Remove-Item Env:PRISMLY_SHIM
```

Linux or macOS:

```bash
PRISMLY_SHIM=1 python tests/browser_journey.py
PRISMLY_SHIM=1 python tests/final_ui.py
```

Simulated-storage results must not be treated as proof of persistence
across real browser restarts.

An installed Chromium executable can optionally be selected using the
`CHROMIUM_EXECUTABLE` environment variable.

For detailed test results, see:

- [Testing Documentation](./docs/TESTING.md)
- [Recorded Test Results](./docs/test-results/)
- [Regression Test Scripts](./tests/)

---

## Security and Privacy

Prismly follows a local-first processing model.

Project analysis takes place within the user's browser without
requiring transmission to a Prismly backend or external AI provider.

| Privacy Consideration | Implementation |
|---|---|
| Project analysis | Performed in the browser |
| External AI requests | Not used |
| Application backend | Not required |
| Mandatory accounts | Not required |
| Application telemetry | Not implemented |
| Project persistence | Browser localStorage |
| Backup format | JSON |
| Local data encryption | Not implemented |
| User-controlled deletion | Clear and reset controls |

Additional safeguards include:

- Escaping of user-provided content in major rendering paths.
- Input validation.
- Saved-state validation.
- Evidence provenance controls.
- Explicit conflict-resolution requirements.
- Storage availability feedback.
- Best-effort concurrent-tab protection.

### Important Privacy Considerations

Local-first operation does not mean that information is encrypted or
inaccessible to other software.

Project information and exported backups are stored in plaintext.

People with access to the same browser profile, device or exported
files may be able to access project information.

Users should avoid entering highly sensitive information on shared
or untrusted devices.

Regular backups are recommended because browser storage may be cleared,
restricted or become unavailable.

Prismly is not currently a security-certified application.

---

## Project Structure

```text
Prismly/
│
├── index.html
├── README.md
├── RELEASE_NOTES.md
├── FINAL_HANDOFF.md
├── SUBMISSION_CHECKLIST.md
├── AI_REVIEW_PROMPT.md
│
├── Prismly_Final_Project_Submission_Report.pdf
├── Prismly_Final_Project_Submission_Report.docx
│
├── docs/
│   ├── PRODUCT_REPORT.md
│   ├── TESTING.md
│   ├── FINAL_HANDOFF.md
│   │
│   ├── historical/
│   │   └── Previous release documentation
│   │
│   └── test-results/
│       ├── static-qa.txt
│       ├── logic-regression.txt
│       ├── round3-ui.txt
│       ├── round3-journey-partial.txt
│       ├── release61-chromium-shim.txt
│       └── http-origin-blocked.txt
│
└── tests/
    ├── qa_check.py
    ├── logic_regression.js
    ├── browser_journey.py
    └── final_ui.py
```

---

## Product Differentiation

Prismly focuses on the project-definition stage rather than attempting
to replace every project-management tool.

Its primary differentiators are:

- Evidence-first requirement discovery.
- Explicit separation of source statements and interpretations.
- Dedicated pre-commitment readiness checks.
- Actionable ambiguity and conflict review.
- Multi-domain clarification.
- Decision-derived roadmaps.
- Local-first operation.
- Transparent rule-based analysis.
- No mandatory AI subscription or API access.
- Minimal setup requirements.

### Relationship to Existing Tools

| Product Category | Primary Focus |
|---|---|
| Task management | Organizing and tracking tasks |
| AI briefing platforms | Automated discovery and document generation |
| Enterprise requirements management | Large-scale traceability and governance |
| General AI assistants | Flexible conversational assistance |
| Prismly | Lightweight evidence-led project clarification and readiness |

Prismly is intended to complement existing productivity and
project-management tools.

It does not claim feature parity with mature enterprise platforms.

### Intended Users

- Freelancers.
- Small digital agencies.
- Software developers.
- Designers.
- Students.
- Researchers.
- Project coordinators.
- Small business owners.
- Individuals planning personal projects.

Commercial demand and product-market fit remain subject to future
user validation.

---

## Known Limitations

Prismly is a functional local-first academic prototype.

The current release has the following limitations:

- Analysis is deterministic and rule-based.
- Contextual or implicit assumptions may be missed.
- Ambiguity and conflict detection can produce false positives.
- Complex natural-language contradictions may not be detected.
- Scope comparison is not semantic impact analysis.
- Domain-specific readiness coverage is not comprehensive.
- Readiness does not independently verify stakeholder agreements.
- One active project workspace is supported.
- No multi-user collaboration.
- No cloud synchronization.
- No document or image ingestion.
- No external project-management integrations.
- No general-purpose dependency graph.
- Local storage and backups are not encrypted.
- Concurrent-tab protection is best-effort.
- Cross-browser and physical-device verification is incomplete.
- Formal accessibility and security audits remain outstanding.
- The complete expanded browser journey requires further verification.

These limitations are intentionally documented to ensure that users
and evaluators understand the actual capabilities of the product.

---

## Product Roadmap

The following roadmap represents proposed future development.

Features listed in this section are not represented as completed
functionality in Release 7.0.

```mermaid
flowchart LR
    A["Release 7.0<br/>Round 3 Final"] --> B["Release 8<br/>Evidence Intelligence"]
    B --> C["Release 9<br/>Adaptive Discovery"]
    C --> D["Release 10<br/>Collaboration"]
    D --> E["Future<br/>Production Readiness"]
```

### Release 7.0 — Round 3 Final

- [x] Evidence and requirement classification
- [x] Smart Assumption Radar
- [x] Universal Life Mode
- [x] Interactive Roadmap
- [x] Clarification management
- [x] Checklist-based readiness gates
- [x] Traceable brief generation
- [x] Scope wording comparison
- [x] JSON backup and restoration
- [x] Light, Dark and System themes
- [x] Custom roadmap tasks
- [x] First-time user guidance
- [x] Expanded regression tests

### Release 8 — Evidence Intelligence

- [ ] Evidence-to-decision graph
- [ ] Atomic requirement extraction
- [ ] Immutable evidence references
- [ ] Explicit assumption lifecycle
- [ ] Requirement dependency mapping
- [ ] Risk and decision relationships
- [ ] Improved analytical accuracy

### Release 9 — Adaptive Discovery

- [ ] Context-aware follow-up questions
- [ ] Deeper domain-specific readiness models
- [ ] Semantic requirement comparison
- [ ] Versioned project baselines
- [ ] Change-impact analysis
- [ ] Advanced roadmap dependencies
- [ ] Multiple project workspaces

### Release 10 — Collaboration

- [ ] Shareable project reviews
- [ ] Stakeholder participation
- [ ] Comments and feedback
- [ ] Approval workflows
- [ ] Decision history
- [ ] Project revision history
- [ ] Optional synchronization

### Future — Production Readiness

- [ ] Document ingestion
- [ ] Selected external integrations
- [ ] Optional encrypted backups
- [ ] Comprehensive browser testing
- [ ] Formal accessibility audit
- [ ] Independent security review
- [ ] Real-world user validation
- [ ] Performance optimization
- [ ] Commercial viability assessment

---

## Documentation

Complete project documentation is included in this repository.

| Document | Description |
|---|---|
| [Final Product Report](./Prismly_Final_Project_Submission_Report.pdf) | Complete project submission report |
| [Editable Report](./Prismly_Final_Project_Submission_Report.docx) | DOCX version of the submission report |
| [Release Notes](./RELEASE_NOTES.md) | Release history and improvements |
| [Product Documentation](./docs/PRODUCT_REPORT.md) | Product capabilities and architecture |
| [Testing Documentation](./docs/TESTING.md) | Testing methodology and limitations |
| [Test Results](./docs/test-results/) | Recorded verification results |
| [Final Handoff](./FINAL_HANDOFF.md) | Technical and product handoff |
| [Submission Checklist](./SUBMISSION_CHECKLIST.md) | Final deployment and submission checks |
| [Historical Documentation](./docs/historical/) | Previous release records |

---

## Deployment

Prismly is suitable for static website hosting.

The application does not require a backend deployment or build step.

### Deploy Using GitHub Pages

1. Push the project files to a GitHub repository.
2. Ensure `index.html` is located in the repository root.
3. Open the repository settings.
4. Navigate to **Pages**.
5. Choose **Deploy from a branch**.
6. Select the `main` branch.
7. Select `/(root)`.
8. Save the configuration.
9. Verify the published application.

After deployment, verify:

- Application loading.
- Complete project workflow.
- Theme switching.
- Refresh and persistence.
- JSON import and export.
- Brief downloads.
- Mobile layout.
- Browser console errors.

---

## Feedback and Bug Reports

Feedback is welcome.

If you discover an issue, please include:

- Browser and operating system.
- Steps required to reproduce the issue.
- Expected behavior.
- Actual behavior.
- Screenshots or console errors, where applicable.

Please do not include confidential project data in public bug reports.

[Open a GitHub Issue](https://github.com/YagnamJoshi/Prismly/issues)

---

## Development Team

<div align="center">

### Team 1272250903

| Team Member |
|---|
| Niddhi Agarwal |
| Yagnam Sanket Joshi |
| Siddhi Singh |

Developed for the **We Code Coders — Round 3 Product Submission**.

**Project:** Prismly  
**Release:** 7.0.0  
**Edition:** Round 3 Final  
**Architecture:** Local-first  
**Category:** Project clarity and requirement discovery

</div>

---

## Acknowledgements

We acknowledge the organizers of We Code Coders for providing an
opportunity to develop, evaluate and refine Prismly through an
iterative product-development process.

The project emphasizes practical problem-solving, transparent
engineering, usability and responsible handling of uncertainty.

---

<div align="center">

# Prismly.

### Make the unclear visible.

### Before it becomes a problem.

**Evidence before assumptions.**

**Decisions before commitments.**

---

Developed by Team 1272250903

[Launch Prismly](https://yagnamjoshi.github.io/Prismly/)
&nbsp;·&nbsp;
[GitHub Repository](https://github.com/YagnamJoshi/Prismly)
&nbsp;·&nbsp;
[Product Report](./Prismly_Final_Project_Submission_Report.pdf)

![Made with JavaScript](https://img.shields.io/badge/Made%20with-JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![Local First](https://img.shields.io/badge/Built%20for-Clarity-6555DB?style=flat-square)
![Team](https://img.shields.io/badge/Team-1272250903-16845E?style=flat-square)

Copyright © 2026 — Team 1272250903

</div>