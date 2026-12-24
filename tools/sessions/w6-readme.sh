# w6: Mitu writes the README shown in the lesson, and saves a screenshot
mkdir -p docs
printf '\x89PNG\r\n\x1a\nfake screenshot' > docs/week-view.png
cat > README.md <<'EOF'
# Timetable

A small web app that shows your school week at a glance, with rooms and exam dates.

[![Tests](https://github.com/mitu/timetable/actions/workflows/test.yml/badge.svg)](https://github.com/mitu/timetable/actions/workflows/test.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

![The week view on a phone, with Monday's classes and a red exam date](docs/week-view.png)

## Features

- Week and day views
- Rooms and teachers for every class
- Exam dates highlighted in red

## Quick start

```bash
git clone https://github.com/mitu/timetable.git
cd timetable
python3 -m http.server 8000
```

Then open http://localhost:8000 in your browser.

## Usage

Add your classes to `data/week.json`, one line per class:

```json
{ "day": "Monday", "subject": "Maths", "room": "4" }
```

> [!NOTE]
> The app saves nothing online. Your timetable stays in your browser.

## Contributing

Bug reports and ideas are welcome: open an [issue](https://github.com/mitu/timetable/issues).
Read [CONTRIBUTING.md](CONTRIBUTING.md) before you send a pull request.

## License

[MIT](LICENSE) © 2026 Mitu Akter
EOF
