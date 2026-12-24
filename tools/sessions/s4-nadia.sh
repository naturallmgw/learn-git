# Nadia's open source timetable app on GitHub (nadia/timetable), and Mitu's fork of it (mitu/timetable)
ghrepo nadia/timetable
(
  export GIT_AUTHOR_NAME=Nadia GIT_AUTHOR_EMAIL=nadia@example.com GIT_COMMITTER_NAME=Nadia GIT_COMMITTER_EMAIL=nadia@example.com
  d="$SBX/others/Nadia/timetable"; mkdir -p "$d"; cd "$d"; git init -q -b main
  printf '# Timetable\n\nA tiny timetable app. Days are listed in days.txt.\n\nDays: Monday to Thursday.\n' > README.md
  cat > CONTRIBUTING.md <<'MD'
# Contributing to Timetable

Thank you for helping! Before you start:

1. Comment on the issue you want to work on, so nobody else starts it too.
2. Make one branch per change, from the newest main.
3. Run ./check.sh before you open a pull request.
4. Sign off your commits (git commit -s): it means you agree to the DCO.
MD
  cat > check.sh <<'SH'
#!/bin/sh
# Every line of days.txt must be a day of the week, with a capital letter.
bad=$(grep -vxE 'Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday' days.txt)
if [ -n "$bad" ]; then echo "check failed, not a day: $bad"; exit 1; fi
echo "check passed: $(wc -l < days.txt) days"
SH
  chmod +x check.sh
  printf 'Monday\nTuesday\nWednesday\nThursday\n' > days.txt
  git add . && git commit -qm "Start timetable app"
  git remote add origin https://github.com/nadia/timetable.git
  git push -q -u origin main
)
# Forking on GitHub copies the repository into Mitu's account
git clone -q --bare "$SBX/gh/nadia/timetable.git" "$SBX/gh/mitu/timetable.git"
