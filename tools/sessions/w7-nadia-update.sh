# w7: Nadia adds dark mode to ui-kit and tags v1.1
as Nadia nadia@example.com nadia/ui-kit 'printf ".dark { background: #111; color: #eee; }\n" > dark.css && git add dark.css && git commit -qm "Add dark mode" && printf ".button { padding: 8px 12px; }\n" > buttons.css && git commit -qam "Wider buttons" && git tag v1.1 && git push -q origin main --tags'
