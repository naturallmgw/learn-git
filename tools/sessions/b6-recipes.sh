# b6: the recipe site on GitHub; Mitu's feature/search (pushed) while Sam pushes to main
git config --global log.decorate short
ghrepo mitu/recipes
mkdir recipes && cd recipes && git init -q
printf 'Recipe site\n\nFamily recipes, written down at last.\n' > README.md
git add README.md && git commit -qm "Start recipe site"
printf '<h1>Recipes</h1>\n<ul>\n  <li>Dal</li>\n</ul>\n' > index.html
git add index.html && git commit -qm "Add index page"
git remote add origin https://github.com/mitu/recipes.git
git push -qu origin main 2>/dev/null
git switch -qc feature/search
printf '<input type="search" placeholder="Find a recipe">\n' > search.html
git add search.html && git commit -qm "Add a search box"
printf 'input { width: 20em; }\n' > search.css
git add search.css && git commit -qm "Style the search box"
git push -qu origin feature/search 2>/dev/null
git switch -q main
as Sam sam@example.com mitu/recipes 'printf "Tomato soup: tomatoes, garlic, basil\n" > soup.md && git add soup.md && git commit -qm "Add tomato soup" && printf "Mango lassi: mango, yoghurt\n" > lassi.md && git add lassi.md && git commit -qm "Add mango lassi" && git push -q'
