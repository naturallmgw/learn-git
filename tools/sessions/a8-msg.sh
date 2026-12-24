# a8: the "editor" for git commit: writes a full message with a body and a trailer into the message file
cat > "$1" <<'M'
Add route 7 to the timetable

Route 7 starts running on 1 February. Its first and last
buses come from the council's new timetable, which also
moves route 5's last bus; that change will follow
separately once the council confirms it.

Closes #15
M
