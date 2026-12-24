# a8: stage only the second hunk of README.md (the export section), as if answering n then y to git add -p
printf 'n\ny\n' | git add -p README.md >/dev/null 2>&1
