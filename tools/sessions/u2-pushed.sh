ghrepo mitu/game
mkdir game && cd game && git init -q
printf '# Star Catcher\n' > README.md
git add README.md && git commit -qm "Start Star Catcher"
printf 'speed = 3\n' > settings.txt
git add settings.txt && git commit -qm "Add game settings"
printf 'score = 0\n' > score.txt
git add score.txt && git commit -qm "Add a score"
git remote add origin https://github.com/mitu/game.git
git push -qu origin main
as Sam sam@example.com mitu/game 'true'
cd ..
