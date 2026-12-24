# b7: squash "oops forgot file" into "Add level 2", the commit just before it
sed -i 's/^pick \([0-9a-f]*\) oops forgot file$/squash \1 oops forgot file/' "$1"
