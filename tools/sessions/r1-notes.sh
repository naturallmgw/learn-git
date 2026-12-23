# Mitu's notes repository with three commits, and an empty repository mitu/notes on GitHub
mkdir notes && cd notes
git init -q
printf '# My notes\nThings to remember.\n' > README.md
git add README.md && git commit -qm "Start notes"
echo "- buy rice and lentils" > shopping.md
git add shopping.md && git commit -qm "Add shopping list"
echo "- tea" >> shopping.md
git commit -qam "Add tea to shopping"
ghrepo mitu/notes
