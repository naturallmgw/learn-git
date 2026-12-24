# b8: the timetable app: release/1.0 branched off at v1.0, main has moved on with features and fixes
ghrepo mitu/timetable
git config --global log.decorate short
mkdir timetable && cd timetable && git init -q
printf '# Timetable\n\nA class timetable for the terminal.\n' > README.md
git add README.md && git commit -qm "Start timetable"
cat > timetable.py <<'PY'
DAYS = ["Sun", "Mon", "Tue", "Wed", "Thu"]

def room(cls):
    return cls["room"]

def show(classes):
    for c in classes:
        print(c["day"], c["name"], room(c))
PY
git add timetable.py && git commit -qm "Add the timetable"
git tag -a v1.0 -m "Version 1.0"
git remote add origin https://github.com/mitu/timetable.git
git push -q -u origin main && git push -q origin v1.0
git switch -qc release/1.0
printf '1.0.0\n' > version.txt
git add version.txt && git commit -qm "Set version to 1.0.0"
git push -q -u origin release/1.0
git switch -q main
printf 'theme = dark\n' > theme.txt
git add theme.txt && git commit -qm "Add dark mode"
sed -i 's/    return cls\["room"\]/    return cls.get("room", "TBA")/' timetable.py
GIT_AUTHOR_NAME=Sam GIT_AUTHOR_EMAIL=sam@example.com git commit -qam "Fix crash when a class has no room"
sed -i 's/room(c))/room(c), c["teacher"])/' timetable.py
git commit -qam "Show the teacher's name"
printf 'import csv\n' > export.py
git add export.py && git commit -qm "Add a CSV export"
printf '2026-02-21\n2026-03-26\n' > holidays.txt
git add holidays.txt && git commit -qm "Add the 2026 holiday list"
printf 'HOLIDAYS = open("holidays.txt").read().split()\n' > holidays.py
git add holidays.py && git commit -qm "Skip classes on holidays"
sed -i 's/print(c\["day"\], /print(c["day"].ljust(3), /' timetable.py
git commit -qam "Pad day names so the columns line up"
git push -q
