# w1: the timetable app, worked on trunk-based by Mitu and Sam
git config --global log.decorate short
ghrepo mitu/timetable
as Sam sam@example.com mitu/timetable 'echo "# Timetable app" > README.md && printf "{\n  \"newSearch\": false\n}\n" > flags.json && git add . && git commit -qm "Start timetable app" && git push -q -u origin main'
