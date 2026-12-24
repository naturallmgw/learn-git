# Mitu's small game, pushed to mitu/game; Sam has a clone too
ghrepo mitu/game
mkdir game && cd game
git init -q
echo "# Star Dodger" > README.md
git add README.md && git commit -qm "Start the game"
echo "ship: moves left and right" > ship.txt
git add ship.txt && git commit -qm "Add the ship"
echo "enemies: fall from the top" > enemies.txt
git add enemies.txt && git commit -qm "Add enemies"
echo "score: +1 per dodge" > score.txt
git add score.txt && git commit -qm "Add score"
echo "menu: Start, Quit" > menu.txt
git add menu.txt && git commit -qm "Add start menu"
git remote add origin https://github.com/mitu/game.git
git push -qu origin main 2>/dev/null
as Sam sam@example.com mitu/game 'true'
