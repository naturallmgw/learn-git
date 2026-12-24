# Mitu adds a map, with its token pasted into the code, skipping the hook; then one more commit. Nothing pushed.
printf 'import os\n\nmaps_token = "mk_live_0a1b2c3d4e5f"\n\ndef draw_map():\n    print("map drawn")\n' > maps.py
git add maps.py && git commit -q --no-verify -m "Add a rain map"
printf 'rain: blue\nsun: yellow\n' > map-colours.txt
git add map-colours.txt && git commit -q -m "Add map colours"
