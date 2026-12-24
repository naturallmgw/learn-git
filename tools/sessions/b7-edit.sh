# b7: stop at "Add level 2" so it can be split
sed -i 's/^pick \([0-9a-f]*\) Add level 2$/edit \1 Add level 2/' "$1"
