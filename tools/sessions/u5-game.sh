cd ~
mkdir game && cd game && git init -q
printf '# Star Catcher\n' > README.md
git add README.md && git commit -qm "Start Star Catcher"
mkdir -p art video
python3 -c "import random; random.seed(7); open('video/trailer.mp4','wb').write(random.randbytes(3000000))"
python3 -c "import random; random.seed(8); open('art/stars.png','wb').write(random.randbytes(40000))"
git add video art && git commit -qm "Add trailer and star art"
printf 'speed = 3\n' > settings.txt
git add settings.txt && git commit -qm "Add game settings"
git rm -q video/trailer.mp4 && git commit -qm "Remove trailer, it is too big"
cd ..
git clone -q --no-local game game-slim
