# Repository and deployment instructions

## A. Publish the working project (Netlify Drop)
1. Extract this ZIP.
2. Open https://app.netlify.com/drop and sign in if prompted.
3. Drag the `Prismly` folder (the folder containing `index.html`) onto the deployment area.
4. Wait for Netlify to publish the static site.
5. Open the generated `*.netlify.app` URL and test the workflow.
6. Copy the public URL into `SUBMISSION_LINKS.md`.

The site is static and does not need a server-side build command.

## B. Publish the source-code repository (GitHub)
1. Sign in to https://github.com.
2. Create a new **public** repository named `prismly-evidence-first-project-clarity`.
3. Do not initialise it with an extra README if you plan to push this folder as-is.
4. In a terminal, navigate to the extracted submission folder and run:

```bash
git init
git add .
git commit -m "Initial Prismly project submission"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/prismly-evidence-first-project-clarity.git
git push -u origin main
```

5. Replace `YOUR-USERNAME` with your GitHub username.
6. Copy the actual repository URL into `SUBMISSION_LINKS.md`.

If Git is not installed, install Git or use GitHub's web interface to upload the project files.

## C. Final verification
- Open the public project URL in a private/incognito browser window.
- Check that the five workflow steps work.
- Test JSON export and brief download.
- Check the repository contains `Prismly/index.html`, `Prismly/README.md`, and the submission documents.
- Ensure `SUBMISSION_LINKS.md` contains the real URLs before submission.
