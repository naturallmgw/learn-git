# b7: move the typo fix above the commit that made the typo (this will conflict)
f="$1"; { grep ' Fix typo in level 1$' "$f"; grep -v ' Fix typo in level 1$' "$f"; } > "$f.new" && mv "$f.new" "$f"
