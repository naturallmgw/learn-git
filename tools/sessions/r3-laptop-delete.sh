# On the laptop: exams is merged into main on GitHub and the branch is deleted there
( cd ~/timetable-laptop && git pull -q --no-rebase && git switch -q main && git pull -q && git merge -q --no-edit exams && git push -q && git push -q origin --delete exams )
