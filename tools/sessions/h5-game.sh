# Mitu's small game, pushed to GitHub, and Rafi's own clone of it in ~/rafi-game.
ghrepo mitu/game
mkdir game && cd game && git init -q
printf 'Star Hopper\n===========\n\nA small game where you hop between stars and collect coins.\nUse the arrow keys to move and the space bar to jump.\n' > README.md
cat > levels.txt <<'EOF'
Level 1: The meadow
  enemies: 2
  time: 60
  music: birds.ogg
  coins: 10
  boss: none
Level 2: The forest
  enemies: 3
  time: 90
  music: wind.ogg
  coins: 15
  boss: none
Level 3: The river
  enemies: 5
  time: 120
  music: water.ogg
  coins: 20
  boss: giant frog
EOF
cat > score.c <<'EOF'
#include <stdio.h>

// Shows the score ten times
int show(int score)
{
    int i;
    for(i = 0; i < 10; i++)
    {
        printf("Score: ");
        printf("%d\n", score);
    }
}

int power(int n)
{
    if(n > 1)
    {
        return power(n-1) * n;
    }
    return 1;
}

int main(int argc, char **argv)
{
    show(power(10));
}
EOF
printf 'Mitu Akter\n' > credits.txt
printf 'echo building\n' > build.sh
git add . && git commit -qm "Start Star Hopper"
git remote add origin https://github.com/mitu/game.git
git push -qu origin main
cd ..
git clone -q https://github.com/mitu/game.git rafi-game
cd rafi-game && git config user.name Rafi && git config user.email rafi@example.com && cd ..
