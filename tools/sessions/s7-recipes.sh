# Mitu's recipe site: a dark-mode branch, and two commits on main just thrown away by git reset --hard HEAD~2
mkdir recipes && cd recipes && git init -q
echo "# Recipe site" > README.md
git add README.md && git commit -qm "Start recipe site"
printf 'Dal\n' > index.md
git add index.md && git commit -qm "Add dal"
printf 'Dal\nRice\n' > index.md && git commit -qam "Add rice"
git switch -qc dark-mode
echo "body { background: #111; }" > style.css
git add style.css && git commit -qm "Add dark style"
echo "menu { background: #222; }" >> style.css && git commit -qam "Darken the menu"
git switch -q main
printf 'Dal\nRice\nFish curry\n' > index.md && git commit -qam "Add fish curry"
echo "Spices: cumin, chilli" > spices.txt
git add spices.txt && git commit -qm "Add spice list"
git reset -q --hard HEAD~2
cd ..
