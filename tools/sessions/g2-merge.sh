# g2: the checks pass on all three Node versions; Sam approves and merges pull request #1 with a merge commit, deleting the branch
as Sam sam@example.com mitu/timetable 'git fetch -q && git merge -q --no-ff origin/add-ci -m "Merge pull request #1 from mitu/add-ci" -m "Run tests on three Node versions" && git push -q && git push -q origin --delete add-ci'
