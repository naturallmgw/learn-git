# s3: Dependabot opens a security update for lodash (pull request #4)
as 'dependabot[bot]' '49699333+dependabot[bot]@users.noreply.github.com' mitu/timetable '
git switch -q -c dependabot/npm_and_yarn/lodash-4.17.21 origin/main &&
sed -i "s/\"lodash\": \"^4.17.20\"/\"lodash\": \"^4.17.21\"/" package.json package-lock.json &&
sed -i "s/\"version\": \"4.17.20\"/\"version\": \"4.17.21\"/; s/lodash-4.17.20.tgz/lodash-4.17.21.tgz/" package-lock.json &&
git commit -q -a -F - <<"M" &&
Bump lodash from 4.17.20 to 4.17.21

Bumps [lodash](https://github.com/lodash/lodash) from 4.17.20 to 4.17.21.
- [Release notes](https://github.com/lodash/lodash/releases)
- [Commits](https://github.com/lodash/lodash/compare/4.17.20...4.17.21)

---
updated-dependencies:
- dependency-name: lodash
  dependency-version: 4.17.21
  dependency-type: direct:production
...

Signed-off-by: dependabot[bot] <support@github.com>
M
git push -q -u origin dependabot/npm_and_yarn/lodash-4.17.21'
