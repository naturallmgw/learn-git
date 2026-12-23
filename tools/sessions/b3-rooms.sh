# b3: meanwhile, Sam adds rooms to Monday on a branch, and Mitu renames Monday's subject on main
git switch -qc rooms
sed -i 's/^Monday: Maths$/Monday: Maths (room 4)/' timetable.txt
git -c user.name=Sam -c user.email=sam@example.com commit -qam "Add Monday's room"
git switch -q main
sed -i 's/^Monday: Maths$/Monday: Further maths/' timetable.txt
git commit -qam "Monday is further maths now"
