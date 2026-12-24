# s6: Nadia reviews pull request #7 and suggests a change; Mitu presses "Commit suggestion" on GitHub
as 'Mitu Akter' mitu@example.com mitu/exam-countdown '
git fetch -q && git switch -q 2-soonest-first && git reset -q --hard origin/2-soonest-first &&
sed -i "s/^  return exams.slice().sort((a, b) => a.date.localeCompare(b.date));/  \/\/ Exams with no date yet go last.\n  return exams.slice().sort((a, b) => (a.date || \"9999\").localeCompare(b.date || \"9999\"));/" site/app.js &&
git commit -qam "Apply suggestion from code review" -m "Co-authored-by: Nadia <nadia@example.com>" && git push -q'
