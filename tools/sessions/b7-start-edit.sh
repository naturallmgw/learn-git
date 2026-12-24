# b7: start an interactive rebase that stops at "Add level 2" (run quietly; the lesson shows the message)
GIT_SEQUENCE_EDITOR="sed -i 's/^pick \([0-9a-f]*\) Add level 2\$/edit \1 Add level 2/'" git rebase -q -i main >/dev/null 2>&1
true
