# b3: a timetable app; Sam and Mitu both changed Wednesday's line
git config --global log.decorate short
mkdir timetable && cd timetable
git init -q
printf 'Monday: Maths\nTuesday: Physics\nWednesday: Chemistry\nThursday: Biology\nFriday: English\n' > timetable.txt
printf 'Old plan: keep Friday free.\n' > old-plan.txt
printf 'Timetable app\nShows the week at a glance.\n' > README.md
git add . && git commit -qm "Start timetable"
git switch -qc sam-wednesday
sed -i 's/^Wednesday: Chemistry$/Wednesday: Chemistry lab/' timetable.txt
git -c user.name=Sam -c user.email=sam@example.com commit -qam "Make Wednesday a lab day"
git switch -q main
sed -i 's/^Wednesday: Chemistry$/Wednesday: Computing/' timetable.txt
git commit -qam "Swap chemistry for computing"
