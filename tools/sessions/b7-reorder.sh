# b7: move the "level select" line to the top of the todo list
f="$1"; { grep ' level select$' "$f"; grep -v ' level select$' "$f"; } > "$f.new" && mv "$f.new" "$f"
