# Nadia's open source timetable app on GitHub (nadia/timetable), and Mitu's fork of it (mitu/timetable)
ghrepo nadia/timetable
as Nadia nadia@example.com nadia/timetable 'echo "# Timetable app" > README.md && git add README.md && git commit -qm "Start timetable app" && printf "Monday\nTuesday\n" > days.txt && git add days.txt && git commit -qm "Add Monday and Tuesday" && git push -q -u origin main'
# Forking on GitHub copies the repository into Mitu's account
git clone -q --bare "$SBX/gh/nadia/timetable.git" "$SBX/gh/mitu/timetable.git"
