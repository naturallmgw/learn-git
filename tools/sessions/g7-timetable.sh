# g7: Mitu's timetable app (Node.js) on the pretend GitHub as mitu/timetable, cloned in ~/timetable
git config --global log.decorate short
ghrepo mitu/timetable
mkdir -p timetable/src timetable/test && cd timetable
git init -q
printf '# Timetable\n\nBus times for our town, with journey lengths worked out for you.\n\nRun `npm start` and open http://localhost:8080.\n' > README.md
cat > package.json <<'JSON'
{
  "name": "timetable",
  "version": "1.4.0",
  "private": true,
  "type": "module",
  "scripts": {
    "start": "node server.js",
    "test": "node --test"
  }
}
JSON
cat > src/time.js <<'JS'
// Minutes from one "HH:MM" time to a later one.
export function minutesBetween(from, to) {
  const [h1, m1] = from.split(':').map(Number);
  const [h2, m2] = to.split(':').map(Number);
  return (h2 * 60 + m2) - (h1 * 60 + m1);
}
JS
cat > package-lock.json <<'JSON'
{
  "name": "timetable",
  "version": "1.4.0",
  "lockfileVersion": 3,
  "requires": true,
  "packages": {
    "": {
      "name": "timetable",
      "version": "1.4.0"
    }
  }
}
JSON
printf 'node_modules/\n' > .gitignore
git add . && git commit -qm "Start the timetable app"
git remote add origin https://github.com/mitu/timetable.git
git push -q -u origin main
