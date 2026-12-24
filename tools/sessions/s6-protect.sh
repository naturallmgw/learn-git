# s6: Mitu turns on the "Protect main" ruleset. A pre-receive hook on the pretend GitHub plays GitHub's part:
# no direct pushes, no force pushes, no deleting main. Merges made "by GitHub" (the session scripts) set BYPASS=1.
cat > "$SBX/gh/mitu/exam-countdown.git/hooks/pre-receive" <<'HOOK'
#!/bin/bash
[ -n "$BYPASS" ] && exit 0
z=0000000000000000000000000000000000000000
while read old new ref; do
  [ "$ref" = refs/heads/main ] || continue
  echo "error: Protected branch update failed for refs/heads/main." >&2
  if [ "$new" = "$z" ]; then echo "error: Cannot delete this branch" >&2
  elif ! git merge-base --is-ancestor "$old" "$new" 2>/dev/null; then echo "error: Cannot force-push to this branch" >&2
  else echo "error: Changes must be made through a pull request." >&2; fi
  exit 1
done
exit 0
HOOK
chmod +x "$SBX/gh/mitu/exam-countdown.git/hooks/pre-receive"
