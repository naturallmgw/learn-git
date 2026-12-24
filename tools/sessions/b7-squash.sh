# b7: squash the typo fix into the commit before it
sed -i 's/^pick \([0-9a-f]*\) Fix typo in level 1$/squash \1 Fix typo in level 1/' "$1"
