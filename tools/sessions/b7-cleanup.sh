# b7: the whole clean-up in one todo list: seven commits become three (prints the edited list)
sed -i -e 's/^pick \([0-9a-f]*\) wip$/fixup \1 wip/' \
       -e 's/^pick \([0-9a-f]*\) Fix typo in level 1$/fixup \1 Fix typo in level 1/' \
       -e 's/^pick \([0-9a-f]*\) oops forgot file$/fixup \1 oops forgot file/' \
       -e 's/^pick \([0-9a-f]*\) Add debug prints$/drop \1 Add debug prints/' \
       -e 's/^pick \([0-9a-f]*\) level select$/reword \1 level select/' "$1"
grep -v '^#' "$1" | grep -v '^$'
