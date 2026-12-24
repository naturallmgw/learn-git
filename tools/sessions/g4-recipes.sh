# g4: the family recipe site, a project site (mitu/recipes) written with links that start with /
git config --global log.decorate short
ghrepo mitu/recipes
mkdir recipes && cd recipes && git init -q
cat > index.html <<'H'
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Family recipes</title>
  <link rel="stylesheet" href="/style.css">
</head>
<body>
  <img src="/images/logo.png" alt="">
  <h1>Family recipes</h1>
  <a href="/dal.html">Dal</a> · <a href="/about.html">About us</a>
</body>
</html>
H
printf 'body { font-family: sans-serif; margin: 2rem; }\n' > style.css
printf '<h1>Dal</h1>\n<p><a href="/">All recipes</a></p>\n' > dal.html
printf '<h1>About us</h1>\n<p><a href="/">All recipes</a></p>\n' > about.html
mkdir images && printf 'PNG' > images/logo.png
git add . && git commit -qm "Start the recipe site"
git remote add origin https://github.com/mitu/recipes.git
git push -q -u origin main
