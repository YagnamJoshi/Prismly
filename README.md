# Prismly — Evidence-first Project Clarity

Prismly is a browser-based prototype that helps turn incomplete client requests into a more traceable project brief. It distinguishes source-backed statements from inferred ambiguity, highlights missing information, supports clarification decisions, and provides a checklist-based readiness review before estimating or committing to work.

## Run the project
1. Extract the ZIP archive.
2. Open `Prismly/index.html` in a modern web browser.
3. Paste the original client request.
4. Select **Analyse request** and review the findings.
5. Work through the clarification questions and readiness gate.
6. Generate and export the project brief.

No installation, backend, API key, or external library is required for this prototype.

## Main capabilities
- Project-type selection and original request input.
- Rule-based extraction of source statements with evidence snippets.
- Separate labels for explicit, inferred, unknown, and possible conflict findings.
- Keyword-based ambiguity checks for vague wording.
- Prioritised clarification questions with answer and status tracking.
- Different readiness checks for discussion, estimation, and commitment.
- Editable traceable brief with text download, copy, and print.
- Basic sentence-level comparison of a later client message.
- JSON export and optional browser-local save.

## Technology
- HTML5 for structure.
- CSS3 for responsive layout and visual design.
- Vanilla JavaScript for application logic and interactive state.
- Browser APIs: localStorage, Blob, URL object URLs, clipboard (where permitted), and print.
- Rule-based keyword/pattern matching; no hosted AI model is integrated.

## Important limitations
This is a prototype, not a production-grade requirements engineering platform. Rule-based analysis may miss paraphrases, context, negation, sarcasm, implicit requirements, domain-specific terminology, and subtle contradictions. The conflict detector checks only a small set of predefined opposing patterns. The scope comparison uses exact sentence matching and is not semantic. Readiness checks are starter checklists, not legal, commercial, security, safety, or technical approval. The user must verify findings with the client.

## Publishing
- **Working public URL:** Not published yet. Deploy the `Prismly` folder using a static host such as Netlify Drop: https://app.netlify.com/drop
- **Source repository:** Not published yet. Create a public GitHub repository and push the contents of this package; instructions are in `Submission_Documents/REPOSITORY_AND_DEPLOYMENT.md`.

Do not submit a made-up URL. Replace the placeholders in `Submission_Documents/SUBMISSION_LINKS.md` after publishing.
