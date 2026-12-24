# Sam moves the published tag v1.0.1 to a newer commit and force-pushes it
as Sam sam@example.com mitu/game 'git fetch -q --tags && git switch -q fix-1.0 && echo "sound: off by default" > sound.txt && git add sound.txt && git commit -qm "Turn sound off by default" && git push -q && git tag -a -f -m "Version 1.0.1" v1.0.1 && git push -q --force origin v1.0.1'
