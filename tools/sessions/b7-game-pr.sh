# b7: Star Catcher with the messy feature/levels branch, already pushed to GitHub for a pull request
ghrepo mitu/star-catcher
git config --global log.decorate short
mkdir game && cd game && git init -q
printf '# Star Catcher\n\nA small game: catch the falling stars.\n' > README.md
git add README.md && git commit -qm "Start Star Catcher"
printf 'speed = 3\n' > player.txt
git add player.txt && git commit -qm "Add the player"
git remote add origin https://github.com/mitu/star-catcher.git
git push -qu origin main
git switch -qc feature/levels
printf 'Level 1: three strs, no wind\n' > levels.txt
git add levels.txt && git commit -qm "Add level 1"
printf 'level1 = calm.ogg\n' > music.txt
git add music.txt && git commit -qm "wip"
sed -i 's/strs/stars/' levels.txt && git commit -qam "Fix typo in level 1"
printf 'Level 2: five stars, wind\n' >> levels.txt
printf '\nTwo levels so far.\n' >> README.md
git commit -qam "Add level 2"
printf 'Level 2: two comets\n' > enemies.txt
git add enemies.txt && git commit -qm "oops forgot file"
printf 'print(score)\n' > debug.txt
git add debug.txt && git commit -qm "Add debug prints"
printf 'Choose a level: 1 2\n' > menu.txt
git add menu.txt && git commit -qm "level select"
git push -qu origin feature/levels
