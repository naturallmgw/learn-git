git switch -qc fares
printf 'Bus fare: 25 taka\n' > fares.txt
git add fares.txt && git commit -qm "Add bus fares"
printf 'Train fare: 120 taka\n' >> fares.txt
git commit -qam "Add train fares"
git switch -q main
git merge -q --no-ff --no-edit fares -m "Merge branch 'fares'"
git push -q
