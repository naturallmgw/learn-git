# b3: Sam deletes old-plan.txt on a branch; Mitu edits it on main
git switch -qc cleanup
git rm -q old-plan.txt
git -c user.name=Sam -c user.email=sam@example.com commit -qm "Remove the old plan"
git switch -q main
printf 'Also keep Thursday afternoon free.\n' >> old-plan.txt
git commit -qam "Add Thursday to the old plan"
