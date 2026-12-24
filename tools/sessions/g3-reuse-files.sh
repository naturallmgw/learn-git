# g3: Mitu has saved the composite action and the two workflows shown in the lesson
mkdir -p .github/actions/setup-site
cat > .github/actions/setup-site/action.yml <<'YML'
name: Set up the site
description: Install Node.js and the project's dependencies
inputs:
  node-version:
    description: Which Node.js version to use
    required: false
    default: "24"
runs:
  using: composite
  steps:
    - uses: actions/setup-node@v4
      with:
        node-version: ${{ inputs.node-version }}
        cache: npm
    - run: npm ci
      shell: bash
YML
cat > .github/workflows/deploy.yml <<'YML'
name: Deploy site

on:
  workflow_call:
    inputs:
      environment:
        description: Which environment to deploy to
        type: string
        required: true

permissions:
  contents: read

jobs:
  deploy:
    runs-on: ubuntu-latest
    environment:
      name: ${{ inputs.environment }}
      url: ${{ vars.SITE_URL }}
    concurrency:
      group: deploy-${{ inputs.environment }}
      cancel-in-progress: false
    permissions:
      contents: read
      id-token: write
    steps:
      - uses: actions/checkout@v4
      - uses: ./.github/actions/setup-site
      - run: npm run build
      - uses: aws-actions/configure-aws-credentials@v4
        with:
          role-to-assume: ${{ vars.AWS_ROLE_ARN }}
          aws-region: ${{ vars.AWS_REGION }}
      - name: Upload the site
        env:
          BUCKET: ${{ vars.BUCKET }}
        run: aws s3 sync dist/ "s3://$BUCKET" --delete
YML
cat > .github/workflows/release.yml <<'YML'
name: Release

on:
  push:
    branches: [main]
  workflow_dispatch:

permissions:
  contents: read

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: ./.github/actions/setup-site
      - run: npm test

  staging:
    needs: test
    uses: ./.github/workflows/deploy.yml
    with:
      environment: staging
    permissions:
      contents: read
      id-token: write

  production:
    needs: staging
    uses: ./.github/workflows/deploy.yml
    with:
      environment: production
    permissions:
      contents: read
      id-token: write
YML
