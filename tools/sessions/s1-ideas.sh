# s1: earlier, before signing was set up, Mitu made a branch "ideas" with two unsigned commits (not pushed)
git switch -q -c ideas HEAD~1
printf '# Ideas\n- a reading list\n' > ideas.md && git add ideas.md && git commit -q --no-gpg-sign -m "Start an ideas list"
printf -- '- learn to sign commits\n' >> ideas.md && git commit -q --no-gpg-sign -am "Add an idea about signing"
git switch -q main
