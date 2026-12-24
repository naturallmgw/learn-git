# w1: a small game with one commit on main, for acting out Git flow
git config --global log.decorate short
mkdir game && cd game
git init -q
echo "# Space game" > README.md
echo "player = ship" > game.txt
git add . && git commit -qm "Start space game"
