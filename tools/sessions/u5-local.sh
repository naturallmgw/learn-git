cd ~
mkdir weather && cd weather && git init -q
printf '# Weather\n' > README.md
git add README.md && git commit -qm "Start weather widget"
printf 'WEATHER_API_KEY=wk_9d1c7a55e2\n' > .env
printf 'show(forecast)\n' > widget.js
git add .env widget.js && git commit -qm "Add forecast widget"
cd ..
