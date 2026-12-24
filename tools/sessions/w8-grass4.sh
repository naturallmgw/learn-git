# w8: Nadia paints a new version of the grass texture
python3 -c "import random; random.seed('grass4'); open('textures/grass.png','wb').write(random.randbytes(3000000))"
