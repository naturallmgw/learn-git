# Sam picks up the menu branch, adds a commit and pushes it
as Sam sam@example.com mitu/recipes 'git fetch -q && git switch -q menu && git reset -q --hard origin/menu && echo "Dal 120, Rice 60" > prices.md && git add prices.md && git commit -qm "Add prices" && git push -q'
