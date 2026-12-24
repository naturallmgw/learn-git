# b7: print the combined message Git offers, then replace it with a better one
cat "$1"
printf 'Add level 2\n\nLevel 2 has five stars, wind and two comets.\n' > "$1"
