mkdir recipes && cd recipes && git init -q
printf '# Recipes\n\nSimple food from home.\n' > README.md
git add README.md && git commit -qm "Start recipe site"
printf 'Dal\n- 1 cup red lentils\n- 3 cups water\n' > dal.md
git add dal.md && git commit -qm "Add dal"
printf 'Rice\n- 1 cup rice\n- 2 cups water\n' > rice.md
git add rice.md && git commit -qm "Add rice"
cd ..
