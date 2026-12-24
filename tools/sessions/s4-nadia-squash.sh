# Nadia squash-merges Mitu's pull request #13 from the fork (GitHub keeps Mitu as the author)
as Nadia nadia@example.com nadia/timetable 'git pull -q && git fetch -q https://github.com/mitu/timetable.git add-friday && git merge -q --squash FETCH_HEAD && GIT_AUTHOR_NAME="Mitu Akter" GIT_AUTHOR_EMAIL=mitu@example.com git commit -qm "Add Friday to the timetable (#13)" && git push -q'
