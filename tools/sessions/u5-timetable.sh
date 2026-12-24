ghrepo mitu/timetable
mkdir timetable && cd timetable && git init -q
printf '# Timetable\n\nBus, train and ferry times for our town.\n' > README.md
git add README.md && git commit -qm "Start timetable app"
printf 'Bus to college\nMon-Fri 08:00\n' > bus.txt
git add bus.txt && git commit -qm "Add bus times"
printf 'TRANSIT_API_KEY=tk_live_8f3a2b1c9d7e\nDB_PASSWORD=sunflower42\n' > config.env
printf 'const city = "Khulna";\nconst apiKey = "tk_live_8f3a2b1c9d7e";\n' > app.js
git add config.env app.js && git commit -qm "Add live arrivals"
printf 'Ferry to the island\nDaily 07:30\n' > ferry.txt
git add ferry.txt && git commit -qm "Add ferry times"
git remote add origin https://github.com/mitu/timetable.git
git push -qu origin main
cd ..
mkdir laptop && git clone -q https://github.com/mitu/timetable.git laptop/timetable
