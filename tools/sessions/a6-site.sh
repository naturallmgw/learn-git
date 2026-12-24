# a6: a small recipe site with nine commits by Mitu and Sam, including a merged branch "search"
sam() { git -c user.name=Sam -c user.email=sam@example.com "$@"; }
mkdir recipe-site && cd recipe-site && git init -q
printf '<h1>Recipes</h1>\n<p>Food we cook at home.</p>\n' > index.html
git add index.html && git commit -qm "Add home page"
printf 'body { font-family: sans-serif; }\nh1 { color: black; }\n' > style.css
git add style.css && git commit -qm "Add a stylesheet"
cat > dal.md <<'R'
# Dal
Serves 2.

1. Rinse the lentills.
2. Boil with water and turmeric for 20 minutes.
3. Add salt and serve.
R
git add dal.md && git commit -qm "Add dal recipe"
sed -i 's/color: black/color: green/' style.css
sam commit -qam "Make headings green"
git switch -qc search
printf '// search the recipes by name\nfunction search(q) {\n  return recipes.filter(r => r.name.includes(q));\n}\n' > search.js
git add search.js && git commit -qm "Add search box"
sed -i 's|<p>Food we cook at home.</p>|<p>Food we cook at home.</p>\n<input id="q" placeholder="Search">\n<script src="search.js"></script>|' index.html
git commit -qam "Link search from the home page"
git switch -q main
printf '# Recipe site\nOur family recipes, as a small website.\n' > README.md
sam add README.md && sam commit -qm "Add README"
git merge -q --no-ff search -m "Merge branch 'search'"
sed -i 's/lentills/lentils/' dal.md
git commit -qam "Fix typo in dal recipe"
