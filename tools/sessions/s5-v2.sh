# s5: Sam merges the community-files pull request (#14), then the co-maintainers merge a fix (#15),
# a breaking change (#16), and a release commit for 2.0.0
as Sam sam@example.com mitu/timetable-kit '
git pull -q && git merge -q --no-ff origin/community -m "Merge pull request #14 from mitu/community" && git push -q && git push -q origin --delete community &&
sed -i "s/Sundy/Sunday/" src/week.js && git commit -qas -m "fix: spell Sunday correctly (#15)" &&
sed -i "s/^  return WEEK.slice();/  return WEEK.map((name) => ({ name, short: name.slice(0, 3) }));/" src/week.js &&
git commit -qas -m "feat!: days() returns objects with a name and a short name (#16)" -m "BREAKING CHANGE: days() now returns objects like { name: \"Monday\", short: \"Mon\" }. For the old list of names, use days().map((d) => d.name)." &&
sed -i "s/\"version\": \"1.3.0\"/\"version\": \"2.0.0\"/" package.json && git commit -qas -m "chore: release 2.0.0" &&
git push -q'
