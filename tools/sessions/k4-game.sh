# k4: a small game; main and hard-mode both change config.txt
git config --global log.decorate short
mkdir game && cd game
git init -q
printf 'title = Space Rescue\nlives = 3\nsound = on\nspeed = 5\nmusic = calm\ncolour = blue\n' > config.txt
printf '# Space Rescue\n\nA tiny game about saving stranded astronauts.\n' > README.md
git add . && git commit -qm "Start the game"
git switch -qc hard-mode
sed -i 's/speed = 5/speed = 8/' config.txt
git commit -qam "Make the ship faster"
sed -i 's/colour = blue/colour = red/' config.txt
echo "enemies = 12" >> config.txt
git commit -qam "Add red enemies"
git switch -q main
sed -i 's/lives = 3/lives = 5/' config.txt
git commit -qam "Give players five lives"
sed -i 's/colour = blue/colour = green/' config.txt
git commit -qam "Paint the ship green"
