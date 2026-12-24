# w7: the timetable app (mitu/timetable) and Nadia's shared ui-kit library (nadia/ui-kit) on GitHub.
# The fake GitHub is a folder on disk, so Git must be allowed to clone submodules from local paths.
# Real https://github.com URLs need no such setting.
git config --global protocol.file.allow always
git config --global log.decorate short
ghrepo mitu/timetable
ghrepo nadia/ui-kit
as Nadia nadia@example.com nadia/ui-kit 'echo "# ui-kit" > README.md && printf ".button { padding: 8px; }\n" > buttons.css && git add . && git commit -qm "Start ui-kit with buttons" && printf ".card { border: 1px solid #ccc; }\n" > cards.css && git add cards.css && git commit -qm "Add cards" && git tag v1.0 && git push -q -u origin main --tags'
as Sam sam@example.com mitu/timetable 'echo "# Timetable" > README.md && printf "<h1>Timetable</h1>\n" > index.html && git add . && git commit -qm "Start timetable app" && git push -q -u origin main'
