# b7: move "Fix typo in level 1" up to just after "Add level 1", and make it a fixup
f="$1"
fix=$(grep ' Fix typo in level 1$' "$f" | sed 's/^pick/fixup/')
grep -v ' Fix typo in level 1$' "$f" | while IFS= read -r line; do
  printf '%s\n' "$line"
  case "$line" in *' Add level 1') printf '%s\n' "$fix" ;; esac
done > "$f.new" && mv "$f.new" "$f"
cat "$f" | grep -v '^#' | grep -v '^$'
