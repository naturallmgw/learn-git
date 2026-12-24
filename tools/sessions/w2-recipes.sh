# w2: the team's recipe site on GitHub (mitu/recipes), with two pull requests already merged in the past
git config --global log.decorate short
ghrepo mitu/recipes
as Sam sam@example.com mitu/recipes 'echo "# Recipe site" > README.md && git add README.md && git commit -qm "Start recipe site" && printf "<h1>Recipes</h1>\n<ul><li>Dal</li><li>Rice</li></ul>\n" > index.html && git add index.html && git commit -qm "Add recipe list" && git push -q -u origin main'
