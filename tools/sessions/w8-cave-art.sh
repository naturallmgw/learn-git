# w8: the first texture and sound for Cave Run
mkdir -p textures sounds
python3 -c "import random; random.seed('rock1'); open('textures/rock.png','wb').write(random.randbytes(2000000))"
python3 -c "import random; random.seed('drip1'); open('sounds/drip.wav','wb').write(random.randbytes(800000))"
