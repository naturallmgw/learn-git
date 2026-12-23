# b1: a notes repository with three commits on main
git config --global log.decorate short
mkdir notes && cd notes
git init -q
printf 'My notes\nThings to remember.\n' > README.md
git add README.md && git commit -qm "Start notes"
printf -- '- buy rice and lentils\n' > shopping.md
git add shopping.md && git commit -qm "Add shopping list"
printf -- '- tea\n' >> shopping.md
git commit -qam "Add tea to shopping"
