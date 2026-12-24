# g2: Mitu's timetable app (Node.js, no dependencies) with two tests, already on the pretend GitHub as mitu/timetable
git config --global log.decorate short
ghrepo mitu/timetable
mkdir -p timetable/src timetable/test && cd timetable
git init -q
echo "# Timetable" > README.md
echo "Bus times for our town, with journey lengths worked out for you." >> README.md
cat > package.json <<'JSON'
{
  "name": "timetable",
  "version": "1.0.0",
  "private": true,
  "type": "module",
  "scripts": {
    "test": "node --test"
  }
}
JSON
cat > src/time.js <<'JS'
// Minutes from one "HH:MM" time to a later one on the same day.
export function minutesBetween(from, to) {
  const [h1, m1] = from.split(':').map(Number);
  const [h2, m2] = to.split(':').map(Number);
  return (h2 * 60 + m2) - (h1 * 60 + m1);
}
JS
cat > test/time.test.js <<'JS'
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { minutesBetween } from '../src/time.js';

test('minutes in the same hour', () => {
  assert.equal(minutesBetween('09:15', '09:40'), 25);
});

test('minutes across an hour', () => {
  assert.equal(minutesBetween('09:50', '10:05'), 15);
});
JS
printf 'node_modules/\n' > .gitignore
git add . && git commit -qm "Start timetable with journey times"
git remote add origin https://github.com/mitu/timetable.git
git push -q -u origin main 2>/dev/null
