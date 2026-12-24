# b5: the timetable app, half-way through adding Friday on feature/friday
git config --global log.decorate short
mkdir timetable && cd timetable && git init -q
printf '# Timetable\n\nMy school week.\n' > README.md
printf 'Monday: Maths\nTuesday: Physics\nWednesday: English\n' > week.txt
git add README.md week.txt && git commit -qm "Start timetable"
git switch -qc feature/friday
printf 'Thursday: Art\n' >> week.txt
git commit -qam "Add Thursday"
printf 'Friday: Music\n' >> week.txt
printf 'body { color: navy; }\n' > colours.css
