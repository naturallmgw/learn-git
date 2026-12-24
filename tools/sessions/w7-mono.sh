# w7: the school's monorepo (mitu/school-apps): three apps and shared code in one repository
git config --global log.decorate short
ghrepo mitu/school-apps
as Sam sam@example.com mitu/school-apps 'mkdir -p apps/timetable apps/library apps/canteen shared/ui docs && echo "# School apps" > README.md && echo "<h1>Timetable</h1>" > apps/timetable/index.html && echo "<h1>Library</h1>" > apps/library/index.html && echo "<h1>Canteen</h1>" > apps/canteen/index.html && echo ".button {}" > shared/ui/buttons.css && echo "How we work" > docs/guide.md && git add . && git commit -qm "Start the school apps monorepo" && git push -q -u origin main'
