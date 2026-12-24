# Mitu's weather app on GitHub (mitu/weather), one commit pushed
ghrepo mitu/weather
mkdir weather && cd weather && git init -q
printf '# Weather\n\nA small forecast app for our town.\n' > README.md
git add README.md && git commit -qm "Start weather app"
git remote add origin https://github.com/mitu/weather.git
git push -qu origin main
cd ..
