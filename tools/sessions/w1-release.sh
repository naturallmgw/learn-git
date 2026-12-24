# w1: an app released as 1.4.0; work for 1.5 has carried on on main
git config --global log.decorate short
mkdir app && cd app
git init -q
echo "# Timetable app" > README.md && printf "def total(a, b):\n    return a - b\n" > sums.py
git add . && git commit -qm "Start timetable app"
echo "1.4.0" > VERSION && git add VERSION && git commit -qm "Release 1.4.0"
git tag -a v1.4.0 -m "Version 1.4.0"
echo "dark mode" > theme.txt && git add theme.txt && git commit -qm "Add dark mode"
echo "week view" > view.txt && git add view.txt && git commit -qm "Add week view"
