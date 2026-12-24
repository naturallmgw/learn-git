# a8: a timetable app with one commit, then a messy working tree: a bug fix, a new feature and a typo fix
mkdir timetable && cd timetable && git init -q
cat > README.md <<'R'
# Timetabel app
Shows when the next bus leaves.

## Running
python3 times.py

## Data
Routes live in routes.csv,
one route per line.
R
cat > times.py <<'P'
def show(h, m):
    return f"{h % 12}:{m:02d}"

print(show(21, 0))
P
printf 'route,first,last\n5,06:00,21:00\n' > routes.csv
git add . && git commit -qm "Start the timetable app"
# the messy afternoon
sed -i 's/{h % 12}:{m:02d}/{h:02d}:{m:02d}/' times.py
cat > export.py <<'P'
import csv

def export(rows, path):
    with open(path, "w", newline="") as f:
        csv.writer(f).writerows(rows)
P
sed -i 's/Timetabel/Timetable/' README.md
printf '\n## Export\nRun python3 export.py to save the timetable as a CSV file.\n' >> README.md
