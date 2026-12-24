# w8: Mitu's small Godot game "Forest Run", whose textures and sounds were committed with plain Git
# (three versions of a 3 MB texture), and the empty GitHub repository mitu/forest-run.
# The fake GitHub is a folder on disk: use file:// URLs so shallow and partial clones work as they do on GitHub.
git config --global log.decorate short
ghrepo mitu/forest-run
git config --global --remove-section url."$SBX/gh/"
git config --global url."file://$SBX/gh/".insteadOf https://github.com/
git config --global protocol.file.allow always
git -C "$SBX/gh/mitu/forest-run.git" config uploadpack.allowFilter true
mkdir forest-run && cd forest-run
git init -q
mkdir -p src textures sounds
printf '# Forest Run\n\nA small platform game made with Godot.\n' > README.md
printf 'extends CharacterBody2D\n\nconst SPEED = 200\nconst JUMP = -400\n' > src/player.gd
# picture-like data that does not compress, the same every run
python3 - <<'PY'
import random
def mk(path, seed, n):
    random.seed(seed); open(path, 'wb').write(random.randbytes(n))
mk('textures/grass.png', 'grass1', 3000000)
mk('textures/sky.png', 'sky1', 2000000)
mk('sounds/jump.wav', 'jump1', 1000000)
PY
git add . && git commit -qm "Start Forest Run"
python3 -c "import random; random.seed('grass2'); open('textures/grass.png','wb').write(random.randbytes(3000000))"
git commit -qam "Brighter grass"
python3 -c "import random; random.seed('grass3'); open('textures/grass.png','wb').write(random.randbytes(3000000))"
git commit -qam "Grass with flowers"
# a copy of this plain-Git history on GitHub too, as an old archive (for the partial clone section)
ghrepo mitu/forest-run-plain
git -C "$SBX/gh/mitu/forest-run-plain.git" config uploadpack.allowFilter true
git push -q "$SBX/gh/mitu/forest-run-plain.git" main
