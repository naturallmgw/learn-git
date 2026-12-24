# b7: fold "oops forgot file" into "Add level 2" (fixup) and drop the debug prints (prints the edited list)
sed -i -e 's/^pick \([0-9a-f]*\) oops forgot file$/fixup \1 oops forgot file/' \
       -e 's/^pick \([0-9a-f]*\) Add debug prints$/drop \1 Add debug prints/' "$1"
grep -v '^#' "$1" | grep -v '^$'
