# s5: Sam merges the templates pull request (#12); a stranger, Lena, opens pull request #13 from her fork
as Sam sam@example.com mitu/timetable-kit 'git pull -q && git merge -q --no-ff origin/templates -m "Merge pull request #12 from mitu/templates" && git push -q && git push -q origin --delete templates'
as Lena lena@example.com mitu/timetable-kit '
git switch -q -c bangla-days &&
printf "// SPDX-License-Identifier: MIT\nmodule.exports = [\"সোমবার\", \"মঙ্গলবার\", \"বুধবার\", \"বৃহস্পতিবার\", \"শুক্রবার\"];\n" > src/bn.js &&
sed -i "s/^function days(options = {}) {/&\n  if (options.locale === \"bn\") return require(\".\/bn.js\").slice();/" src/week.js &&
printf "\nIn Bangla: days({ locale: \"bn\" }).\n" >> README.md &&
git add . && git commit -qs -m "feat: add Bangla day names with days({ locale: \"bn\" })" &&
git push -q origin HEAD:refs/pull/13/head'
