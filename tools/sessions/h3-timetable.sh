# h3: the timetable app with a history that makes blame interesting (real dates in 2025):
# a confusing constant, a whitespace-only reformat, a block moved inside the file,
# a function moved to another file, and a move of everything into app/
git config --global log.decorate short
mkdir timetable && cd timetable && git init -q
c() {  # c WHO DATE MESSAGE: stage everything and commit as WHO on DATE
  local name email
  case "$1" in
    mitu) name="Mitu Akter"; email=mitu@example.com ;;
    sam) name="Sam"; email=sam@example.com ;;
    rafi) name="Rafi"; email=rafi@example.com ;;
    nadia) name="Nadia"; email=nadia@example.com ;;
  esac
  command git add -A
  GIT_AUTHOR_NAME="$name" GIT_AUTHOR_EMAIL="$email" GIT_COMMITTER_NAME="$name" GIT_COMMITTER_EMAIL="$email" \
  GIT_AUTHOR_DATE="$2T10:00:00+0600" GIT_COMMITTER_DATE="$2T10:00:00+0600" command git commit -q -m "$3"
}
cat > timetable.py <<'PY'
DAYS = ["Sun", "Mon", "Tue", "Wed", "Thu"]
MAX_PERIODS = 8
PERIOD_MINUTES = 45

def room(cls):
  """Return the room a class is in, as text."""
  return cls["room"]

def show(classes):
  for c in classes:
    print(c["day"], c["period"], c["name"], room(c))

def periods(day):
  return range(1, MAX_PERIODS + 1)
PY
c mitu 2025-01-05 "Start the timetable"
sed -i 's/  return cls\["room"\]/  return cls.get("room", "TBA")/' timetable.py
c sam 2025-01-12 "Show TBA when a class has no room"
cat >> timetable.py <<'PY'

def free_periods(day, classes):
  busy = [c["period"] for c in classes if c["day"] == day]
  return [p for p in periods(day) if p not in busy]
PY
c rafi 2025-02-02 "Add a function to find free periods"
sed -i 's/^MAX_PERIODS = 8$/MAX_PERIODS = 7/' timetable.py
c nadia 2025-02-20 "Limit the day to seven periods

From March 2025 the school's new bell times drop period 8, so
nothing can be booked after period 7. Discussed with the head
teacher in issue #31."
cat > timetable.py <<'PY'
DAYS           = ["Sun", "Mon", "Tue", "Wed", "Thu"]
MAX_PERIODS    = 7
PERIOD_MINUTES = 45

def room(cls):
    """Return the room a class is in, as text."""
    return cls.get("room", "TBA")

def show(classes):
    for c in classes:
        print(c["day"], c["period"], c["name"], room(c))

def periods(day):
    return range(1, MAX_PERIODS + 1)

def free_periods(day, classes):
    busy = [c["period"] for c in classes if c["day"] == day]
    return [p for p in periods(day) if p not in busy]
PY
c sam 2025-03-03 "Reformat: four-space indents, aligned constants"
cat > timetable.py <<'PY'
DAYS           = ["Sun", "Mon", "Tue", "Wed", "Thu"]
MAX_PERIODS    = 7
PERIOD_MINUTES = 45

def room(cls):
    """Return the room a class is in, as text."""
    return cls.get("room", "TBA")

def periods(day):
    return range(1, MAX_PERIODS + 1)

def free_periods(day, classes):
    busy = [c["period"] for c in classes if c["day"] == day]
    return [p for p in periods(day) if p not in busy]

def show(classes):
    for c in classes:
        print(c["day"], c["period"], c["name"], room(c))
PY
c mitu 2025-03-10 "Keep the period functions together"
cat > helpers.py <<'PY'
def room(cls):
    """Return the room a class is in, as text."""
    return cls.get("room", "TBA")
PY
cat > timetable.py <<'PY'
from helpers import room

DAYS           = ["Sun", "Mon", "Tue", "Wed", "Thu"]
MAX_PERIODS    = 7
PERIOD_MINUTES = 45

def periods(day):
    return range(1, MAX_PERIODS + 1)

def free_periods(day, classes):
    busy = [c["period"] for c in classes if c["day"] == day]
    return [p for p in periods(day) if p not in busy]

def show(classes):
    for c in classes:
        print(c["day"], c["period"], c["name"], room(c))
PY
c rafi 2025-04-01 "Move room() into helpers.py"
mkdir app && command git mv timetable.py app/timetable.py && command git mv helpers.py app/helpers.py
c sam 2025-04-15 "Move the code into app/"
sed -i 's/room(c))$/room(c), c["teacher"])/' app/timetable.py
c nadia 2025-05-02 "Show the teacher's name"
