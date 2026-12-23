ghrepo mitu/timetable
mkdir timetable && cd timetable && git init -q
printf '# Timetable\n\nWhen the buses, trains and ferries leave.\n' > README.md
git add README.md && git commit -qm "Start timetable app"
printf 'Bus to college\nMon-Fri 08:00\nSat     10:00\n' > bus.txt
git add bus.txt && git commit -qm "Add bus times"
printf 'Train to Dhaka\nDaily 07:15\n' > train.txt
git add train.txt && git commit -qm "Add train times"
sed -i 's/08:00/09:30/' bus.txt && git commit -qam "Change weekday bus to 09:30"
printf 'Ferry to the island\nDaily 14:00\n' > ferry.txt
git add ferry.txt && git commit -qm "Add ferry times"
git remote add origin https://github.com/mitu/timetable.git
git push -qu origin main
as Sam sam@example.com mitu/timetable 'true'
cd ..
