# s6: Rafi's pull request #8 (issue #4) and Nadia's #9 (issue #5) are reviewed and squash-merged
as Rafi rafi@example.com mitu/exam-countdown '
git fetch -q && git merge -q --ff-only origin/main &&
cat > site/storage.js <<"J" &&
// Keep the list of exams in the browser, so it survives a reload.
function saveExams(exams) {
  localStorage.setItem("exams", JSON.stringify(exams));
}

function loadExams() {
  return JSON.parse(localStorage.getItem("exams") || "[]");
}
J
sed -i "s|  <script src=\"app.js\"></script>|  <script src=\"app.js\"></script>\n  <script src=\"storage.js\"></script>|" site/index.html &&
git add . && git commit -qm "feat: remember exams in the browser (#8)" && BYPASS=1 git push -q'
as Nadia nadia@example.com mitu/exam-countdown '
git fetch -q && git merge -q --ff-only origin/main &&
printf "\n## Adding an exam\n\nType the subject and the date, then press Add. Your list is saved in this browser.\n" >> README.md &&
git commit -qam "docs: explain how to add an exam (#9)" && BYPASS=1 git push -q'
