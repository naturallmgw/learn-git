# Sam adds another commit to menu and pushes it; then Mitu's editor fetches in the background
as Sam sam@example.com mitu/recipes 'git pull -q --rebase && echo "photo: dal.jpg" > photos.md && git add photos.md && git commit -qm "Add photos" && git push -q'
git fetch 2>/dev/null
