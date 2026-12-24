# w5: Mitu saves the issue form files shown in the lesson
mkdir -p .github/ISSUE_TEMPLATE
cat > .github/ISSUE_TEMPLATE/bug_report.yml <<'EOF'
name: Bug report
description: Something in the timetable app doesn't work.
title: "[Bug]: "
labels: ["bug", "triage"]
body:
  - type: markdown
    attributes:
      value: |
        Thanks for reporting a bug! Please search the open issues first.
  - type: input
    id: version
    attributes:
      label: App version
      description: You'll find it on the About page.
      placeholder: "e.g. 1.4.0"
    validations:
      required: true
  - type: textarea
    id: what-happened
    attributes:
      label: What happened?
      description: What did you do, what did you expect, and what happened instead?
      placeholder: |
        1. Open Monday
        2. Remove every class
        3. The app goes blank
    validations:
      required: true
  - type: dropdown
    id: device
    attributes:
      label: Where did it happen?
      multiple: true
      options:
        - Android phone
        - iPhone
        - Desktop browser
    validations:
      required: true
  - type: textarea
    id: logs
    attributes:
      label: Error messages
      description: Paste any error text. It is shown as code, so no need for backticks.
      render: shell
  - type: checkboxes
    id: checks
    attributes:
      label: Before you send
      options:
        - label: I searched the existing issues and this is new.
          required: true
EOF
cat > .github/ISSUE_TEMPLATE/feature_request.md <<'EOF'
---
name: Idea for the app
about: Suggest something the timetable app could do.
title: ''
labels: enhancement
assignees: ''
---

**What would you like the app to do?**

**Why would it help you?**
EOF
cat > .github/ISSUE_TEMPLATE/config.yml <<'EOF'
blank_issues_enabled: false
contact_links:
  - name: Ask a question
    url: https://github.com/mitu/timetable/discussions
    about: Questions and ideas that aren't ready yet go in Discussions.
EOF
