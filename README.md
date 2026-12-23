# Branch Line

A Git and GitHub course drawn as a railway map: nine lines of stations, from your first commit to branches, rebase, remotes, undoing mistakes, searching history, Git's internals, team workflows, GitHub Actions, security and open source.

Live: https://naturallmgw.github.io/learn-git/

- Built with Astro and MDX; deployed to GitHub Pages by `.github/workflows/deploy.yml` on every push to `main`.
- Lessons are `src/pages/lessons/*.mdx`; the course plan is `src/data/curriculum.js`.
- Terminal sessions marked `console run` are run with real Git by `python3 tools/run-sessions.py`, which writes the real output into the lesson (`--check` verifies it is up to date).
- The playgrounds (`<Lab>`) run `public/gitsim.js`, a small model of Git, drawn by `public/lab.js`. `node tools/check.mjs` builds nothing itself: run it after `npm run build` to check every challenge's solution reaches its goals, plus quizzes, figures and links.
- Figures are drawn by the scripts in `tools/figs/` (`python3 tools/figs/build.py`) into `src/figs/`.
- Progress ("Mark station visited") is kept in the browser under `git-done` and synced to an NLM Learn account by https://naturallmgw.github.io/sync.js.
