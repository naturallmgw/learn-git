# k4: a sound branch, one of whose commits was cherry-picked onto main
git config --global log.decorate short
mkdir space-game && cd space-game
git init -q
printf '# Space Rescue\n\nA tiny game abuot saving stranded astronauts.\n' > README.md
printf 'title = Space Rescue\nlives = 3\n' > config.txt
git add . && git commit -qm "Start the game"
git switch -qc sound
echo "jump = jump.wav" > sounds.txt
git add sounds.txt && git commit -qm "Add jump sound"
sed -i 's/abuot/about/' README.md
git commit -qam "Fix typo in README"
echo "music = space-theme.ogg" >> sounds.txt
git commit -qam "Add music"
git switch -q main
git cherry-pick sound~1 >/dev/null
echo "speed = 5" >> config.txt
git commit -qam "Add speed setting"
