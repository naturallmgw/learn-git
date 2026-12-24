# h2: the family recipe site, with half a year of history by four people (real dates in 2025)
git config --global log.decorate short
mkdir recipes && cd recipes && git init -q
c() {  # c WHO DATE MESSAGE: stage everything and commit as WHO on DATE
  local name email
  case "$1" in
    mitu) name="Mitu Akter"; email=mitu@example.com ;;
    sam) name="Sam"; email=sam@example.com ;;
    rafi) name="Rafi"; email=rafi@example.com ;;
    nadia) name="Nadia"; email=nadia@example.com ;;
  esac
  command git add -A
  GIT_AUTHOR_NAME="$name" GIT_AUTHOR_EMAIL="$email" GIT_COMMITTER_NAME="$name" GIT_COMMITTER_EMAIL="$email" \
  GIT_AUTHOR_DATE="$2T10:00:00+0600" GIT_COMMITTER_DATE="$2T10:00:00+0600" command git commit -q -m "$3"
}
printf '# Family recipes\n\nRecipes from our family kitchen.\n' > README.md
cat > index.html <<'H'
<h1>Family recipes</h1>
<ul id="list"></ul>
H
c mitu 2025-01-06 "Start the recipe site"
mkdir recipes
printf '# Dal\n\n- 1 cup red lentils\n- 1 tsp turmeric\n' > recipes/dal.md
c mitu 2025-01-08 "Add dal recipe"
printf '# Tomato soup\n\n- 4 tomatoes\n- 1 cup water\n' > recipes/tomato-soup.md
c sam 2025-01-10 "Add tomato soup"
printf 'body { font-family: sans-serif; }\n' > style.css
c mitu 2025-01-14 "Add a stylesheet"
cat > search.js <<'J'
function search(query) {
  return recipes.filter(r => r.title.includes(query));
}
J
echo '<input id="search" placeholder="Search">' >> index.html
c rafi 2025-01-20 "Add a search box"
printf '# Fish curry\n\n- 500 g fish\n- 2 tbsp mustard oil\n' > recipes/fish-curry.md
c nadia 2025-01-27 "Add fish curry"
cat > units.js <<'J'
// Unit conversion for recipes

function toGrams(amount, unit) {
  if (unit === "cup") return amount * 240;
  return amount;
}
J
c sam 2025-02-03 "Add unit conversion"
printf 'function printRecipe() {\n  window.print();\n}\n' > print.js
echo '<button id="print-btn">Print</button>' >> index.html
c mitu 2025-02-10 "Add a print button"
sed -i 's/r.title.includes(query)/r.title.toLowerCase().includes(query.toLowerCase())/' search.js
c rafi 2025-02-12 "Make search ignore case"
printf '# Mango lassi\n\n- 1 mango\n- 1 cup yogurt\n' > recipes/mango-lassi.md
c nadia 2025-02-17 "Add mango lassi"
sed -i 's/>Print</>Print recipe</' index.html
c mitu 2025-02-20 "Label the print button more clearly"
sed -i 's/  if (unit === "cup") return amount \* 240;/  if (unit === "cup") return amount * 240;\n  if (unit === "tbsp") return amount * 15;/' units.js
c sam 2025-02-24 "Support tablespoons in toGrams"
echo '<footer>Made with love in Dhaka</footer>' >> index.html
c mitu 2025-03-03 "Add a footer"
command git tag v1.0
sed -i 's/^function search(query) {$/function search(query) {\n  if (!query) return recipes;/' search.js
c rafi 2025-03-05 "Fix search for empty queries

An empty search box used to show nothing. Now it shows every recipe.

Fixes #12"
printf '\n![A bowl of dal](dal.jpg)\n' >> recipes/dal.md
c nadia 2025-03-10 "Add a photo to the dal recipe"
mkdir js && command git mv search.js js/search.js && command git mv units.js js/units.js && command git mv print.js js/print.js
sed -i 's/^<input/<script src="js\/search.js"><\/script>\n<input/' index.html
c sam 2025-03-14 "Move scripts into js/"
printf '# Chicken biryani\n\n- 2 cups basmati rice\n- 500 g chicken\n' > recipes/chicken-biryani.md
c mitu 2025-03-20 "Add chicken biryani"
command git rm -q recipes/fish-curry.md
printf 'Recipes from our family kitchen, one file each in recipes/.\n' >> README.md
c nadia 2025-03-27 "Tidy the recipes folder"
sed -i 's/  if (unit === "cup") return amount \* 240;/  if (unit === "cup") return Math.round(amount * 240);/' js/units.js
c sam 2025-04-02 "Round toGrams results"
printf '@media (prefers-color-scheme: dark) {\n  body { background: #222; color: #eee; }\n}\n' >> style.css
c rafi 2025-04-07 "Add a dark theme"
sed -i 's/  if (unit === "tbsp") return amount \* 15;/  if (unit === "tbsp") return amount * 15;\n  if (unit === "tsp") return amount * 5;/' js/units.js
c mitu 2025-04-15 "Add teaspoons to toGrams"
printf '# Rice pudding\n\n- 1/2 cup rice\n- 1 litre milk\n' > recipes/rice-pudding.md
c nadia 2025-04-22 "Add rice pudding"
sed -i '/print-btn/d' index.html
command git rm -q js/print.js
sed -i 's/<h1>Family recipes<\/h1>/<header><h1>Family recipes<\/h1><\/header>/' index.html
c rafi 2025-04-29 "Tidy up the header

Wrap the title in a header element and remove clutter.

Closes #19"
sed -i 's/^\/\/ Unit conversion for recipes$/\/\/ Unit conversion for recipes\n\/\/ TODO: convert grams back to cups/' js/units.js
c sam 2025-05-06 "Add a TODO for converting back"
printf '\n## Bangla\n\nআমাদের পরিবারের রান্নার রেসিপি।\n' >> README.md
c mitu 2025-05-13 "Add a Bangla line to the README"
printf '<h1>Contact us</h1>\n<!-- TODO: add a form -->\n' > contact.html
c nadia 2025-05-20 "Add a contact page"
sed -i 's/^  return amount;$/  throw new Error("Unknown unit: " + unit);/' js/units.js
c sam 2025-05-27 "Make toGrams reject unknown units

Fixes #23"
sed -i 's/r.title.toLowerCase().includes(query.toLowerCase())/(r.title + r.ingredients).toLowerCase().includes(query.toLowerCase())/' js/search.js
c rafi 2025-06-03 "Search ingredients as well as titles"
echo '<p id="count"></p>' >> index.html
c mitu 2025-06-10 "Show how many recipes there are"
