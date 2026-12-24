# k4: a timetable with a criss-cross merge between Mitu's and Sam's branches
git config --global log.decorate short
mkdir timetable && cd timetable
git init -q
printf 'Sunday: Maths\nMonday: Physics\nTuesday: Chemistry\nWednesday: Biology\nThursday: English\n' > week.txt
git add week.txt && git commit -qm "Start the week"
git switch -qc sam
sed -i 's/Monday: Physics/Monday: Physics (lab)/' week.txt
git commit -qam "Sam: Physics is in the lab"
git switch -q main
sed -i 's/Thursday: English/Thursday: English (library)/' week.txt
git commit -qam "Mitu: English is in the library"
git merge -q --no-edit sam
git switch -q sam
git merge -q --no-edit main~1
