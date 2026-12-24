# s3: the team's timetable web app (mitu/timetable), a small Node.js project started by Sam
git config --global log.decorate short
ghrepo mitu/timetable
as Sam sam@example.com mitu/timetable '
cat > package.json <<"J"
{
  "name": "timetable",
  "version": "1.2.0",
  "private": true,
  "scripts": {
    "start": "node app.js",
    "test": "node --test"
  },
  "dependencies": {
    "express": "^4.21.2",
    "lodash": "^4.17.20"
  },
  "devDependencies": {
    "eslint": "^9.17.0"
  }
}
J
cat > package-lock.json <<"J"
{
  "name": "timetable",
  "version": "1.2.0",
  "lockfileVersion": 3,
  "requires": true,
  "packages": {
    "": {
      "name": "timetable",
      "version": "1.2.0",
      "dependencies": {
        "express": "^4.21.2",
        "lodash": "^4.17.20"
      }
    },
    "node_modules/lodash": {
      "version": "4.17.20",
      "resolved": "https://registry.npmjs.org/lodash/-/lodash-4.17.20.tgz",
      "license": "MIT"
    }
  }
}
J
cat > app.js <<"J"
const express = require("express");
const _ = require("lodash");

const app = express();
const classes = [
  { name: "Physics", start: "11:00" },
  { name: "Maths", start: "09:00" },
];

app.get("/week", (req, res) => {
  res.json(_.sortBy(classes, "start"));
});

app.get("/hello", (req, res) => {
  res.send("<h1>Hello, " + req.query.name + "!</h1>");
});

app.listen(3000);
J
printf "# Timetable\n\nA week planner for students.\n" > README.md
git add . && git commit -qm "Start timetable web app" && git tag -a v1.2.0 -m "Version 1.2.0" && git push -q -u origin main --follow-tags'
