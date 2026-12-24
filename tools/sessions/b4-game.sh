# b4: Star Catcher, a small game with months of branches: some merged, some not, some gone from GitHub
git config --global log.decorate short
D() { local t="$1"; shift; GIT_AUTHOR_DATE="$t +0600" GIT_COMMITTER_DATE="$t +0600" command git "$@"; }
ghrepo mitu/game
mkdir game && cd game && command git init -q
printf '# Star Catcher\n\nA small game: catch the falling stars.\n' > README.md
D 2025-08-02T10:00:00 add README.md && D 2025-08-02T10:00:00 commit -qm "Start Star Catcher"
printf 'score = 0\n' > score.txt
D 2025-08-03T10:00:00 add score.txt && D 2025-08-03T10:00:00 commit -qm "Add score counter"
command git remote add origin https://github.com/mitu/game.git
D 2025-08-03T10:05:00 push -qu origin main 2>/dev/null
# an old menu branch, merged in September
D 2025-09-10T10:00:00 switch -qc old-menu
printf 'Menu: Play, Quit\n' > menu.txt
D 2025-09-10T10:00:00 add menu.txt && D 2025-09-10T10:00:00 commit -qm "Draw the start menu"
D 2025-09-11T10:00:00 switch -q main
D 2025-09-11T10:00:00 merge -q --no-ff old-menu -m "Merge branch 'old-menu'"
# an experiment that went nowhere
D 2025-10-05T10:00:00 switch -qc experiment
printf 'font = pixel\n' > font.txt
D 2025-10-05T10:00:00 add font.txt && D 2025-10-05T10:00:00 commit -qm "Try a pixel font"
D 2025-10-05T11:00:00 switch -q main
# levels: pushed, merged through a pull request, deleted on GitHub
D 2025-12-10T10:00:00 switch -qc feature/levels
printf 'Level 1: three stars\n' > levels.txt
D 2025-12-10T10:00:00 add levels.txt && D 2025-12-10T10:00:00 commit -qm "Add level 1"
printf 'Level 2: five stars\n' >> levels.txt
D 2025-12-11T10:00:00 commit -qam "Add level 2"
D 2025-12-11T10:05:00 push -qu origin feature/levels 2>/dev/null
D 2025-12-12T10:00:00 switch -q main
D 2025-12-12T10:00:00 merge -q --no-ff feature/levels -m "Merge branch 'feature/levels'"
# the jump fix, merged
D 2025-12-20T10:00:00 switch -qc fix/jump
printf 'jump = 4\n' > physics.txt
D 2025-12-20T10:00:00 add physics.txt && D 2025-12-20T10:00:00 commit -qm "Lower the jump height"
D 2025-12-20T11:00:00 switch -q main
D 2025-12-20T11:00:00 merge -q fix/jump
# the HUD, squash-merged
D 2025-12-22T10:00:00 switch -qc feature/hud
printf 'HUD: score top left\n' > hud.txt
D 2025-12-22T10:00:00 add hud.txt && D 2025-12-22T10:00:00 commit -qm "Show the score on screen"
D 2025-12-22T11:00:00 switch -q main
D 2025-12-22T11:00:00 merge -q --squash feature/hud >/dev/null
D 2025-12-22T11:00:00 commit -qm "Add a HUD (squashed)"
D 2025-12-22T11:05:00 push -q origin main 2>/dev/null
# work in progress with a vague name
D 2025-12-28T10:00:00 switch -qc sound
printf 'jump.wav\n' > sounds.txt
D 2025-12-28T10:00:00 add sounds.txt && D 2025-12-28T10:00:00 commit -qm "Add jump sound"
D 2025-12-28T10:05:00 push -qu origin sound 2>/dev/null
D 2025-12-28T11:00:00 switch -q main
# meanwhile on GitHub: feature/levels was deleted after its pull request, and Sam pushed a branch
command git --git-dir="$SBX/gh/mitu/game.git" branch -D feature/levels >/dev/null
as Sam sam@example.com mitu/game 'git switch -qc feature/boss && echo "Boss: giant comet" > boss.txt && git add boss.txt && git commit -qm "Add a boss fight" && git push -qu origin feature/boss'
