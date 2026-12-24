# a7: a small Python game with one commit (which wrongly includes db.sqlite) and lots of untracked clutter
mkdir game && cd game && git init -q
printf '# Space Rocks\nA small game written in Python.\n' > README.md
mkdir src && printf 'print("Space Rocks")\n' > src/game.py
printf 'high scores v1\n' > db.sqlite
git add . && git commit -qm "Start the game"
mkdir -p build src/__pycache__ logs .vscode
printf 'binary game\n' > build/game.exe
printf 'compiled\n' > src/__pycache__/game.cpython-312.pyc
printf 'started\n' > logs/debug.log
printf 'API_KEY=sk-test-123\n' > .env
printf 'mac folder settings\n' > .DS_Store
printf '{ "editor.fontSize": 14 }\n' > .vscode/settings.json
