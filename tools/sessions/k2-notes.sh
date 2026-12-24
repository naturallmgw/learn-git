# Mitu's notes repository: a few commits, two tags, a branch and a remote on GitHub.
ghrepo mitu/notes
mkdir notes && cd notes && git init -q
printf 'My notes\n' > README.md
git add README.md && git commit -qm "Start notes"
printf -- '- rice\n- lentils\n' > shopping.md
git add shopping.md && git commit -qm "Add shopping list"
git tag v0.1
printf -- '- tea\n' >> shopping.md
git commit -qam "Add tea"
git tag -a v1.0 -m "Version 1.0"
git remote add origin https://github.com/mitu/notes.git
git push -qu origin main --tags 2>/dev/null
git remote set-head origin main
git branch ideas
printf 'Learn Git properly\n' > goals.md
git add goals.md && git commit -qm "Add goals"
cd ..
