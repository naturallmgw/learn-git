# b7: mark the vague "level select" commit for reword
sed -i 's/^pick \([0-9a-f]*\) level select$/reword \1 level select/' "$1"
