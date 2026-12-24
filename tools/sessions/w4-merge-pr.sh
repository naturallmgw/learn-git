# w4: Sam approves pull request #4, the checks pass, and it is squash-merged on GitHub; the branch is deleted
as Sam sam@example.com mitu/recipes 'git fetch -q && git merge -q --squash origin/fix-typo && GIT_AUTHOR_NAME="Mitu Akter" GIT_AUTHOR_EMAIL="mitu@example.com" git commit -q -m "Fix typo in about page (#4)" && BYPASS=1 git push -q && git push -q origin --delete fix-typo'
