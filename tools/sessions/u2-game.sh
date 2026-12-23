mkdir game && cd game && git init -q
printf '# Star Catcher\n\nA small game: catch the falling stars.\n' > README.md
git add README.md && git commit -qm "Start Star Catcher"
printf 'speed = 3\nlives = 3\n' > settings.txt
git add settings.txt && git commit -qm "Add game settings"
cd ..
