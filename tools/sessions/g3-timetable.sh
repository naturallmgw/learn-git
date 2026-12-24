# g3: Mitu's timetable site (a static site built with npm) on the pretend GitHub as mitu/timetable, cloned in ~/timetable
git config --global log.decorate short
ghrepo mitu/timetable
mkdir -p timetable/src timetable/.github/workflows && cd timetable
git init -q
printf '# Timetable\nBus times for our town, as a small website.\n' > README.md
cat > package.json <<'JSON'
{
  "name": "timetable",
  "version": "1.4.0",
  "private": true,
  "type": "module",
  "scripts": {
    "build": "node build.js",
    "test": "node --test"
  }
}
JSON
printf '<h1>Bus times</h1>\n' > src/index.html
printf 'node_modules/\ndist/\n' > .gitignore
cat > .github/workflows/ci.yml <<'YML'
name: CI
on:
  push:
    branches: [main]
  pull_request:
permissions:
  contents: read
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: 24
          cache: npm
      - run: npm ci
      - run: npm test
YML
git add . && git commit -qm "Start the timetable site with CI"
git remote add origin https://github.com/mitu/timetable.git
git push -q -u origin main
