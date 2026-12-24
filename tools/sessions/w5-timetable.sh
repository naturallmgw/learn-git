# w5: the team's timetable app on GitHub (mitu/timetable), started by Sam
git config --global log.decorate short
ghrepo mitu/timetable
as Sam sam@example.com mitu/timetable 'echo "# Timetable" > README.md && printf "function firstClass(list) {\n  return list[0].name;\n}\n" > list.js && git add README.md list.js && git commit -qm "Start timetable app" && printf "Monday: Maths, Room 4\n" > monday.txt && git add monday.txt && git commit -qm "Add Monday" && git push -q -u origin main'
