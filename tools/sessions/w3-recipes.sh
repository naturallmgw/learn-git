# w3: the recipe site (mitu/recipes); Sam has pushed a branch add-timer and opened pull request #7 for it
git config --global log.decorate short
ghrepo mitu/recipes
as Sam sam@example.com mitu/recipes 'echo "# Recipe site" > README.md && printf "<h1>Recipes</h1>\n" > index.html && git add . && git commit -qm "Start recipe site" && git push -q -u origin main'
as Sam sam@example.com mitu/recipes 'git switch -qc add-timer && printf "// Count down, then beep when the food is ready\nfunction startTimer(minutes) {\n  setTimeout(beep, minutes * 1000);\n}\n" > timer.js && git add timer.js && git commit -qm "Add cooking timer" && echo "<button onclick=\"startTimer(10)\">Start timer</button>" >> index.html && git commit -qam "Add a button that starts the timer" && git push -q -u origin add-timer'
# GitHub keeps a read-only ref for every pull request
command git --git-dir="$SBX/gh/mitu/recipes.git" update-ref refs/pull/7/head refs/heads/add-timer
