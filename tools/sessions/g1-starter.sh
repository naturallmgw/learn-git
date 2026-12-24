# g1: on github.com, Mitu picks the "Simple workflow" starter in the Actions tab and presses Commit changes
as "Mitu Akter" mitu@example.com mitu/hello-actions 'mkdir -p .github/workflows && cat > .github/workflows/blank.yml <<"YML"
name: CI

on:
  push:
    branches: [ "main" ]
  pull_request:
    branches: [ "main" ]
  workflow_dispatch:

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Run a one-line script
        run: echo Hello, world!

      - name: Run a multi-line script
        run: |
          echo Add other actions to build,
          echo test, and deploy your project.
YML
git add .github && git commit -qm "Create blank.yml" && git push -q'
