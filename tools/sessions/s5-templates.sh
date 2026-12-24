# s5: Mitu saves the issue forms, chooser settings and pull request template shown in the lesson
mkdir -p .github/ISSUE_TEMPLATE
cat > .github/ISSUE_TEMPLATE/bug_report.yml <<'Y'
name: Bug report
description: timetable-kit gives a wrong result or an error.
labels: ["bug", "triage"]
body:
  - type: input
    id: version
    attributes:
      label: Version
      placeholder: "1.3.0"
    validations:
      required: true
  - type: textarea
    id: code
    attributes:
      label: The smallest code that shows the problem
      render: js
    validations:
      required: true
  - type: textarea
    id: result
    attributes:
      label: What did you expect, and what happened instead?
    validations:
      required: true
Y
cat > .github/ISSUE_TEMPLATE/feature_idea.yml <<'Y'
name: Feature idea
description: Suggest something timetable-kit could do.
title: "[Idea]: "
labels: ["enhancement", "triage"]
body:
  - type: markdown
    attributes:
      value: |
        timetable-kit is kept small on purpose. Ideas that take a few lines
        and help most users are the likeliest to be accepted.
  - type: textarea
    id: problem
    attributes:
      label: What problem would it solve?
      description: Describe what you're trying to do, not only the solution you have in mind.
    validations:
      required: true
  - type: textarea
    id: api
    attributes:
      label: What could it look like in code?
      placeholder: 'days({ locale: "bn" })'
      render: js
  - type: dropdown
    id: help
    attributes:
      label: Would you like to make the change yourself?
      options:
        - Yes, and I know how
        - Yes, with some guidance
        - No, I'm only suggesting it
    validations:
      required: true
Y
cat > .github/ISSUE_TEMPLATE/config.yml <<'Y'
blank_issues_enabled: false
contact_links:
  - name: Ask a question
    url: https://github.com/mitu/timetable-kit/discussions/categories/q-a
    about: Questions like "how do I...?" get faster answers in Discussions.
  - name: Report a security problem
    url: https://github.com/mitu/timetable-kit/security/advisories/new
    about: Please report security problems privately, never in an issue.
Y
cat > .github/pull_request_template.md <<'Y'
## What this changes

<!-- One or two sentences. Link the issue it fixes, e.g. "Closes #12". -->

## Why

## How I tested it

- [ ] `./check.sh` passes
- [ ] I updated the README if the way people use the library changed

## Checklist

- [ ] My commits are signed off (`git commit -s`), as CONTRIBUTING.md asks
- [ ] This pull request does one thing
- [ ] "Allow edits by maintainers" is ticked, so a maintainer can make small fixes
Y
