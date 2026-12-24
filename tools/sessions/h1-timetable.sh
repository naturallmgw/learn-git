ghrepo mitu/timetable
mkdir timetable && cd timetable && git init -q
printf '# Timetable\n' > README.md
git add README.md && git commit -qm "Start timetable app"
printf 'Bus to college\nMon-Fri 08:00\n' > bus.txt
git add bus.txt && git commit -qm "Add bus times"
git switch -qc trains
printf 'Train to Dhaka\nDaily 06:15\n' > train.txt
git add train.txt && git commit -qm "Add train times"
printf 'Sat-Sun 07:40\n' >> train.txt
git commit -qam "Add weekend trains"
git switch -q main
printf 'Ferry to the island\nDaily 07:00\n' > ferry.txt
git add ferry.txt && git commit -qm "Add ferry times"
git merge -q --no-ff trains -m "Merge branch 'trains'"
git tag -a v1.0 -m "Version 1.0"
printf 'Night bus\nFri-Sat 23:30\n' > night.txt
git add night.txt && git commit -qm "Add night buses"
git remote add origin https://github.com/mitu/timetable.git
git push -qu origin main trains --tags
git switch -qc fares
printf 'Bus: 20 taka\n' > fares.txt
git add fares.txt && git commit -qm "Add fare table"
printf 'Students: half price\n' >> fares.txt
git commit -qam "Add student discount"
git switch -q main
sed -i 's/07:00/07:30/' ferry.txt
git commit -qam "Fix ferry time"
as Sam sam@example.com mitu/timetable 'printf "Eid holidays: no buses\n" > holiday.txt && git add holiday.txt && git commit -qm "Add holiday timetable" && git push -q'
git fetch -q
cd ..
