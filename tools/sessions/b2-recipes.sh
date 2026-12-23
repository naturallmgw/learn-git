# b2: a recipe site with a soup branch two commits ahead of main
git config --global log.decorate short
mkdir recipes && cd recipes
git init -q
printf 'Recipe site\n\nFamily recipes, written down at last.\n' > README.md
git add README.md && git commit -qm "Start recipe site"
printf 'Index\n- dal\n' > index.md
git add index.md && git commit -qm "Add index page"
git switch -qc soup
printf 'Lentil soup: lentils, onion, cumin\n' > soup.md
git add soup.md && git commit -qm "Add lentil soup"
printf 'Tomato soup: tomatoes, garlic, basil\n' >> soup.md
git commit -qam "Add tomato soup"
git switch -q main
