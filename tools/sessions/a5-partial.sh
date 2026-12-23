# a5: stage only the first hunk of recipe.md, as if the learner answered y then n to git add -p
printf 'y\nn\n' | git add -p recipe.md >/dev/null 2>&1
