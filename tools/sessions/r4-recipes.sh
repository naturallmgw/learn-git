# mitu/recipes on GitHub: Mitu's clone in ~/recipes (2 commits pushed), Sam has a clone too
ghrepo mitu/recipes
mkdir recipes && cd recipes
git init -q
echo "# Recipe site" > README.md
git add README.md && git commit -qm "Start recipe site"
printf 'Dal\nRice\n' > index.md
git add index.md && git commit -qm "Add recipe list"
git remote add origin https://github.com/mitu/recipes.git
git push -qu origin main 2>/dev/null
as Sam sam@example.com mitu/recipes 'true'
