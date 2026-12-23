# mitu/timetable on GitHub, cloned twice: ~/timetable (the desktop) and ~/timetable-laptop
ghrepo mitu/timetable
mkdir timetable && cd timetable
git init -q
echo "# Timetable" > README.md
git add README.md && git commit -qm "Start timetable"
echo "Monday: Maths, Physics" > week.txt
git add week.txt && git commit -qm "Add Monday"
git remote add origin https://github.com/mitu/timetable.git
git push -qu origin main 2>/dev/null
cd ~ && git clone -q https://github.com/mitu/timetable.git timetable-laptop 2>/dev/null
cd ~/timetable
