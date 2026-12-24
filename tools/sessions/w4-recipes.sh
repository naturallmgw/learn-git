# w4: the recipe site (mitu/recipes) with main protected. A pre-receive hook on the pretend GitHub
# plays the part of GitHub's rules: no direct pushes, no force pushes, no deleting main.
# Merges made "by GitHub" (the session scripts) set BYPASS=1.
git config --global log.decorate short
ghrepo mitu/recipes
as Sam sam@example.com mitu/recipes 'echo "# Recipe site" > README.md && printf "Our familly recipes.\n" > about.md && git add . && git commit -qm "Start recipe site" && printf "<h1>Recipes</h1>\n" > index.html && git add index.html && git commit -qm "Add home page" && git push -q -u origin main'
cat > "$SBX/gh/mitu/recipes.git/hooks/pre-receive" <<'HOOK'
#!/bin/bash
[ -n "$BYPASS" ] && exit 0
z=0000000000000000000000000000000000000000
while read old new ref; do
  [ "$ref" = refs/heads/main ] || continue
  echo "error: Protected branch update failed for refs/heads/main." >&2
  if [ "$new" = "$z" ]; then echo "error: Cannot delete this branch" >&2
  elif ! git merge-base --is-ancestor "$old" "$new" 2>/dev/null; then echo "error: Cannot force-push to this branch" >&2
  else echo "error: Changes must be made through a pull request." >&2; fi
  exit 1
done
exit 0
HOOK
chmod +x "$SBX/gh/mitu/recipes.git/hooks/pre-receive"
