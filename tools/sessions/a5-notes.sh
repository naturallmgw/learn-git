# a5: a notes repository with one commit: README.md and a ten-line recipe.md
mkdir notes && cd notes && git init -q
printf '# My notes\nThings to remember.\n' > README.md
cat > recipe.md <<'R'
# Dal
Serves 2.

Ingredients:
- 1 cup red lentils
- 3 cups water
- 1 tsp turmeric
- salt

Method:
1. Rinse the lentils.
2. Boil with water and turmeric for 20 minutes.
3. Add salt and serve.
R
git add README.md recipe.md && git commit -qm "Start notes"
