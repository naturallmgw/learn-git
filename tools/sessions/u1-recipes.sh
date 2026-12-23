mkdir recipes && cd recipes && git init -q
printf '# Recipes\n\nSimple food from home.\n' > README.md
printf 'Dal\n- 1 cup red lentils\n- 3 cups water\n- turmeric, salt\n' > dal.md
git add . && git commit -qm "Start recipe site"
printf 'Rice\n- 1 cup rice\n- 2 cups water\n' > rice.md
git add rice.md && git commit -qm "Add rice"
printf -- '- a squeeze of lime\n' >> dal.md
git commit -qam "Add lime to dal"
printf '.DS_Store\nbuild/\n' > .gitignore
git add .gitignore && git commit -qm "Ignore build output"
cd ..
