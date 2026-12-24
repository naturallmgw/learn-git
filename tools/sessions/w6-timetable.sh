# w6: the timetable app on GitHub (mitu/timetable) with a one-line README
git config --global log.decorate short
ghrepo mitu/timetable
as Sam sam@example.com mitu/timetable 'echo "# timetable" > README.md && printf "<h1>Timetable</h1>\n" > index.html && mkdir -p data && printf "[]\n" > data/week.json && git add . && git commit -qm "Start timetable app" && git push -q -u origin main'
