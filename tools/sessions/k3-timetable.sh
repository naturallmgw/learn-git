# k3: a timetable app with a big file edited many times, pushed to GitHub
git config --global log.decorate short
ghrepo mitu/timetable
git config --global --remove-section url."$SBX/gh/"
git config --global url."file://$SBX/gh/".insteadOf https://github.com/
git config --global protocol.file.allow always
git -C "$SBX/gh/mitu/timetable.git" config uploadpack.allowFilter true
mkdir timetable && cd timetable
git init -q
python3 - <<'PY'
days = ['Sunday','Monday','Tuesday','Wednesday','Thursday']
rows = []
subj = ['Maths','Physics','Chemistry','Biology','English','Bangla','History','Art']
for cls in range(6, 11):
    for d in days:
        for h in range(8, 16):
            rows.append('Class %d  %-9s %02d:00  room %d  %s' % (cls, d, h, cls * 100 + h, subj[(h + cls) % 8]))
open('timetable.txt','w').write('\n'.join(rows) + '\n')
PY
printf '# Timetable\n\nA class timetable for the whole week.\n' > README.md
git add . && git commit -qm "Start timetable"
for i in 1 2 3 4 5 6 7 8 9 10 11 12; do
  sed -i "$((i*16))s/room [0-9]*/room $((900+i))/" timetable.txt
  echo "- change $i" >> README.md
  git commit -qam "Move a class to room $((900+i))"
done
git remote add origin https://github.com/mitu/timetable.git
git push -q -u origin main
