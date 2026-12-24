# w1: Sam reviews Mitu's pull request #1 and presses "Create a merge commit" on GitHub, which then deletes the branch
as Sam sam@example.com mitu/recipes 'git fetch -q && git merge -q --no-ff origin/add-dal-recipe -m "Merge pull request #1 from mitu/add-dal-recipe" -m "Add dal recipe" && git push -q && git push -q origin --delete add-dal-recipe'
