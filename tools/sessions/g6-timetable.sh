# g6: mitu/timetable on GitHub with two open pull requests: Sam's branch dark-mode (#21)
# and one from Nadia's fork (#22), which exists on GitHub only as refs/pull/22/head
ghrepo mitu/timetable
mkdir timetable && cd timetable && git init -q
printf '# Timetable\nShows your classes for the week.\n' > README.md
printf 'export const classes = [];\n' > app.js
git add . && git commit -qm "Start the timetable app"
printf '.room { display: block; }\n' > style.css
git add style.css && git commit -qm "Add styles"
git remote add origin https://github.com/mitu/timetable.git
git push -q -u origin main 2>/dev/null
as Sam sam@example.com mitu/timetable 'git switch -q -c dark-mode && printf ".dark { background: #111; }\n" >> style.css && git commit -qam "Add dark mode" && git push -q -u origin dark-mode && git push -q origin dark-mode:refs/pull/21/head'
as Nadia nadia@example.com mitu/timetable 'printf "export const classes = [];\nexport const byStart = (a, b) => a.start - b.start;\n" > app.js && git commit -qam "Sort classes by start time" && git push -q origin HEAD:refs/pull/22/head'
