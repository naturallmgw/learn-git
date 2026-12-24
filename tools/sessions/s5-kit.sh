# s5: Mitu's open source library mitu/timetable-kit, with a few outside contributors
git config --global log.decorate short
ghrepo mitu/timetable-kit
as 'Mitu Akter' mitu@example.com mitu/timetable-kit '
cat > LICENSE <<"T"
MIT License

Copyright (c) 2025 Mitu Akter

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
T
mkdir -p src
cat > src/week.js <<"T"
// SPDX-License-Identifier: MIT
// timetable-kit: small helpers for weekly timetables.

const WEEK = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"];

function days() {
  return WEEK.slice();
}

module.exports = { days };
T
cat > check.sh <<"T"
#!/bin/sh
# The library must load, and days() must return at least five days.
n=$(node -e "console.log(require(\"./src/week.js\").days().length)") || exit 1
if [ "$n" -lt 5 ]; then echo "check failed: only $n days"; exit 1; fi
echo "check passed: days() returns $n days"
T
chmod +x check.sh
printf "{\n  \"name\": \"timetable-kit\",\n  \"version\": \"1.0.0\",\n  \"license\": \"MIT\",\n  \"main\": \"src/week.js\"\n}\n" > package.json
printf "# timetable-kit\n\nSmall helpers for weekly timetables.\n\n    const { days } = require(\"timetable-kit\");\n" > README.md
git add . && git commit -qm "Start timetable-kit" && git tag -a v1.0.0 -m "Version 1.0.0" && git push -q -u origin main --follow-tags'
as Rafi rafi@example.com mitu/timetable-kit 'sed -i "s/^const WEEK = .*/&\nconst WEEKEND = [\"Saturday\", \"Sundy\"];/; s/^function days() {/function days(options = {}) {\n  if (options.weekend) return WEEK.concat(WEEKEND);/" src/week.js && git commit -qas -m "feat: add weekend days with days({ weekend: true })" && git push -q'
as Nadia nadia@example.com mitu/timetable-kit 'git pull -q && printf "\nWith the weekend: days({ weekend: true }).\n" >> README.md && git commit -qas -m "docs: show the weekend option in the README" && git push -q'
as 'Mitu Akter' mitu@example.com mitu/timetable-kit 'git pull -q && sed -i "s/\"version\": \"1.0.0\"/\"version\": \"1.3.0\"/" package.json && git commit -qam "Release 1.3.0" && git tag -a v1.3.0 -m "Version 1.3.0" && git push -q --follow-tags'
