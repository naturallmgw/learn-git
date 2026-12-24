# w1: the team's recipe site on GitHub (mitu/recipes); Sam has pushed the first commits
git config --global log.decorate short
ghrepo mitu/recipes
as Sam sam@example.com mitu/recipes 'echo "# Recipe site" > README.md && git add README.md && git commit -qm "Start recipe site" && printf "Recipes:\n- rice\n" > index.md && git add index.md && git commit -qm "Add recipe index" && git push -q -u origin main'
