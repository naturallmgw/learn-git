# s6: Sam's pull request #6 (issue #3) is approved and squash-merged while Mitu works on #2
as Sam sam@example.com mitu/exam-countdown '
git fetch -q && git merge -q --ff-only origin/main && git switch -q -c 3-today-tomorrow &&
cat > site/app.js <<"J" &&
// Exam Countdown: how many days are left until each exam.
const DAY = 24 * 60 * 60 * 1000;

function daysLeft(exam, today) {
  return Math.round((new Date(exam.date) - new Date(today)) / DAY);
}

function label(exam, today) {
  const n = daysLeft(exam, today);
  if (n === 0) return "today";
  if (n === 1) return "tomorrow";
  return "in " + n + " days";
}

if (typeof module !== "undefined") module.exports = { daysLeft, label };
J
cat > tests/label.test.js <<"J" &&
const assert = require("node:assert");
const { label } = require("../site/app.js");

test("says today and tomorrow", () => {
  assert.strictEqual(label({ date: "2026-03-01" }, "2026-03-01"), "today");
  assert.strictEqual(label({ date: "2026-03-02" }, "2026-03-01"), "tomorrow");
  assert.strictEqual(label({ date: "2026-03-05" }, "2026-03-01"), "in 4 days");
});
J
git add . && git commit -qm "feat: say today and tomorrow" && git push -q -u origin 3-today-tomorrow &&
git switch -q main && git merge -q --squash 3-today-tomorrow && git commit -qm "feat: say today and tomorrow (#6)" && BYPASS=1 git push -q && git push -q origin --delete 3-today-tomorrow'
