# w1: a branch add-search with three commits, while main moved on by one commit
git config --global log.decorate short
mkdir site && cd site
git init -q
echo "# Recipe site" > README.md && git add . && git commit -qm "Start recipe site"
git switch -qc add-search
echo "<input>" > search.html && git add . && git commit -qm "Add search box"
echo "<button>Go</button>" >> search.html && git commit -qam "Add search button"
sed -i 's/Go/Search/' search.html && git commit -qam "Fix button label"
git switch -q main
echo "Recipes: rice, dal" > index.md && git add . && git commit -qm "Add recipe index"
