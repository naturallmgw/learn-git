# a8: the "editor" for git commit --amend: corrects the issue number in the message
sed -i 's/Closes #15/Closes #16/' "$1"
