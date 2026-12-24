# s6: Mitu saves the team files shown in the lesson: three workflows, CODEOWNERS, a PR template, CONTRIBUTING.md
mkdir -p .github/workflows
cat > .github/workflows/ci.yml <<'Y'
name: CI

on:
  pull_request:
  push:
    branches: [main]

permissions:
  contents: read

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: 22
      - run: node tests/run.js
Y
cat > .github/workflows/pages.yml <<'Y'
name: Deploy the site

on:
  push:
    branches: [main]
  workflow_dispatch:

permissions:
  contents: read
  pages: write
  id-token: write

concurrency:
  group: pages
  cancel-in-progress: false

jobs:
  deploy:
    runs-on: ubuntu-latest
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    steps:
      - uses: actions/checkout@v4
      - uses: actions/configure-pages@v5
      - uses: actions/upload-pages-artifact@v3
        with:
          path: site
      - id: deployment
        uses: actions/deploy-pages@v4
Y
cat > .github/workflows/release.yml <<'Y'
name: Release

on:
  push:
    tags: ["v[0-9]+.[0-9]+.[0-9]+"]

permissions:
  contents: write

jobs:
  release:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: 22
      - run: node tests/run.js
      - name: Zip the site
        run: zip -r "exam-countdown-$GITHUB_REF_NAME.zip" site
      - name: Publish the release
        env:
          GH_TOKEN: ${{ github.token }}
        run: gh release create "$GITHUB_REF_NAME" "exam-countdown-$GITHUB_REF_NAME.zip" --generate-notes --verify-tag
Y
cat > .github/CODEOWNERS <<'Y'
# Every pull request asks Mitu or Sam to review it.
*            @mitu @sam
# Workflows and team rules: Mitu.
/.github/    @mitu
Y
cat > .github/pull_request_template.md <<'Y'
Closes #

## What this changes

## How I tested it

- [ ] `node tests/run.js` passes
Y
cat > CONTRIBUTING.md <<'Y'
# How we work

- **Workflow:** GitHub flow. `main` is always ready to deploy; every change is a branch and a pull request.
- **Branches:** issue number and a short name, e.g. `2-soonest-first`.
- **Commits and pull request titles:** Conventional Commits (`feat:`, `fix:`, `docs:`, `chore:`).
- **Before you push:** run `node tests/run.js`.
- **Review:** one approval. The author merges with **Squash and merge** once CI is green.
- **Behind main?** Rebase on `origin/main`, test, then `git push --force-with-lease`.
- **Releases:** Mitu tags `vX.Y.Z` on `main`; the Release workflow does the rest.
Y
