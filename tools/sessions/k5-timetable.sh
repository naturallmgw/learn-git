# k5: a timetable app on GitHub, with two merged branches lying around
git config --global log.decorate short
ghrepo mitu/timetable
mkdir timetable && cd timetable
git init -q
printf 'Sunday: Maths\nMonday: Physics\n' > week.txt
printf '# Timetable\n\nThe class timetable for the week.\n' > README.md
git add . && git commit -qm "Start the timetable"
git switch -qc tuesday
echo "Tuesday: Chemistry" >> week.txt && git commit -qam "Add Tuesday"
git switch -q main && git merge -q tuesday
git switch -qc wednesday
echo "Wednesday: Biology" >> week.txt && git commit -qam "Add Wednesday"
git switch -q main && git merge -q wednesday
git remote add origin https://github.com/mitu/timetable.git
git push -q -u origin main
