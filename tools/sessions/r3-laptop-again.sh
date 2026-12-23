# On the laptop: another commit on exams, pushed
( cd ~/timetable-laptop && git pull -q --rebase && echo "Chemistry exam: 14 March" >> exams.txt && git commit -qam "Add Chemistry exam" && git push -q )
