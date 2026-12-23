# On the laptop: pick up the exams branch, add a commit, push
( cd ~/timetable-laptop && git fetch -q && git switch -q exams && echo "Physics exam: 12 March" >> exams.txt && git commit -qam "Add Physics exam" && git push -q )
