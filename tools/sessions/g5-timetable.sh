# g5: Mitu's timetable app with Conventional Commits, released as v1.0.0, then four more commits (two of them Sam's)
ghrepo mitu/timetable
mkdir timetable && cd timetable && git init -q
printf '# Timetable\nShows your classes for the week.\n' > README.md
printf '{\n  "name": "timetable",\n  "version": "1.0.0"\n}\n' > package.json
printf 'export const classes = [];\n' > app.js
git add . && git commit -qm "chore: start the timetable app"
printf 'export const classes = [];\nexport function week() { return classes; }\n' > app.js
git commit -qam "feat: show this week's classes"
sed -i 's/return classes;/return classes.sort(byStart);/' app.js
git commit -qam "fix: sort classes by start time"
git tag -a v1.0.0 -m "Version 1.0.0"
git remote add origin https://github.com/mitu/timetable.git
git push -q -u origin main --follow-tags 2>/dev/null
printf '.room { display: block; }\n' > style.css
git add style.css && git commit -qm "fix: show the room on small screens"
git push -q 2>/dev/null
as Sam sam@example.com mitu/timetable 'printf ".dark { background: #111; }\n" >> style.css && git commit -qam "feat: add dark mode" && git push -q'
git pull -q 2>/dev/null
printf '\n## Adding a class\nEdit classes in app.js.\n' >> README.md
git commit -qam "docs: explain how to add a class"
git push -q 2>/dev/null
as Sam sam@example.com mitu/timetable 'git pull -q && printf "export function ics() {}\n" > calendar.js && git add calendar.js && git commit -qm "feat: export the week to a calendar file" && git push -q'
git pull -q 2>/dev/null
