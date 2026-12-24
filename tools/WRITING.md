# Writing a Branch Line lesson

Branch Line is a Git and GitHub course (Astro + MDX) drawn as a railway map: 9 "lines" (parts) of
"stations" (lessons). Source: `/mnt/project-files/git-learning-site/site/`. The plan of every lesson
(id, title, level, topics, what the learner builds, slug) is in `src/data/curriculum.js`. Read it,
then read the model lesson `src/pages/lessons/first-repository.mdx` (station 1·4) in full before
writing anything. Every lesson follows its shape.

## What a lesson must contain (in this order)

1. Frontmatter (copy the model's fields): `layout: ../../layouts/Lesson.astro`, `title` (the
   curriculum title, maybe shortened), `line` (a, b, r, u, h, k, w, g, s), `module` (e.g. `b3`),
   `meta` (" · " separated: "about N minutes · real Git sessions · N playgrounds · N challenges ·
   5-question quiz · 3 exercises"), `lede` (2 to 3 sentences, in double quotes, no double quotes
   inside). Leave out `video`, `videoNote` and `more`: videos are added separately later.
2. Imports: Fig, Lab, Quiz, Callout (only what you use).
3. `## The picture`: a `<Fig>` (your own figure, see below) and "Three ideas carry this lesson:"
   with three numbered, bold-led ideas.
4. Teaching sections (`##`, with `###` inside if needed) covering EVERY topic listed for the station
   in curriculum.js, properly: what it is, why it exists, how to use it, what goes wrong. Real
   `console run` sessions (below) show every Git command in action. Use tables, `<Callout>`s
   (kinds: note, tip, warn, core = how Git works inside, gh = what GitHub shows), and GitHub
   specifics where relevant.
5. `## Try it`: a free `<Lab>` playground set up so the learner can explore this lesson's commands.
6. `## Challenges`: 2 to 4 `<Lab>` challenges with goals that check themselves (see below). For
   lessons about GitHub's website or Actions, where the playground can't model the topic, challenges
   may instead be clear written tasks with full solutions in `<details>`, but include at least one
   playground challenge if any Git command in the lesson fits (the `github ...` commands below
   simulate pushes by teammates and pull request merges).
7. A "mistakes" or "when things go wrong" section where it helps.
8. `## Quiz`: `<Quiz>` with exactly 5 questions, 4 options each, the right answer's position
   varied, and an explanation (`w`) for each.
9. `## Exercises`: 3 `<details>` blocks, each a task with its full answer inside.
10. `## Build: ...`: a numbered walk-through of the "You'll build" item from curriculum.js, done on
    the learner's own computer (and GitHub where relevant), then a command cheat-sheet table.

Length: a full lesson is typically 18 to 35 KB of MDX. Write the whole thing; no placeholders,
no "coming soon", no TODOs.

## Voice and accuracy

- Plain, friendly, exact English. Second person ("you"). Short sentences. Explain every new word the
  first time. Assume the learner is clever but new.
- People in examples: Mitu Akter (the learner, mitu@example.com, GitHub user `mitu`), Sam (a
  teammate), Rafi, Nadia. Projects: notes, a recipe site, a small game, a timetable app.
- Be correct about Git and GitHub as of late 2026. Git output in `console run` blocks comes from the
  real Git 2.43 installed here, so it is right by construction. For behaviour added in newer Git,
  say "Git 2.x and later". For GitHub's website, describe buttons and settings by their current
  names and paths (e.g. Settings > Branches, Settings > Rules > Rulesets); if you aren't sure of an
  exact label, describe it in a way that stays true. Never invent commands, flags or settings.
- Every command shown must exist and work as described. Every claim about what a command does must
  be something the real-git session or your knowledge confirms.

## Real Git sessions: ```console run

Show Git commands in fenced blocks whose language is `console` and whose meta starts with `run`.
Write only the `$ ` command lines (and optional `# ` comment lines above the first command; a comment
further down is written `$ # like this` and is shown as a comment); then run

    python3 tools/run-sessions.py src/pages/lessons/<slug>.mdx

which runs every command with real Git in a sandbox and writes the real output under each command.
Re-run it every time you change a block. `python3 tools/run-sessions.py --check <file>` must pass.

- Each lesson gets one sandbox: a home folder `/home/mitu` for Mitu Akter, `init.defaultBranch=main`,
  a fixed clock (each git command moves it on one minute from 1 Jan 2026 09:00 +0600), so commit ids
  are stable from run to run. Blocks run in order and share state (files, folders, current folder).
- Meta words: `run new` starts a fresh sandbox; `run setup=NAME` starts fresh and first runs
  `tools/sessions/NAME.sh` silently (it can leave you inside a repository); `run before=NAME` runs a
  script silently in the current sandbox before the block (e.g. "meanwhile, Sam pushes");
  `seqedit=NAME` uses `tools/sessions/NAME.sh` as the editor for `git rebase -i` (the script gets the
  todo file path as $1; edit it with sed); `edit=NAME` as the commit message editor; `show=N` keeps
  only the first N lines of each command's output.
- Name your session scripts after your lesson's module id: `tools/sessions/b3-conflict.sh`.
- Fake GitHub: any `https://github.com/OWNER/NAME.git` URL works; make the repository first in a
  setup/before script with `ghrepo OWNER/NAME` (an empty bare repo). In scripts, `as Sam sam@example.com
  OWNER/NAME 'commands...'` runs commands in Sam's own clone of that repository (cloned on first use),
  e.g. `as Sam sam@example.com mitu/notes 'echo hi > s.txt && git add s.txt && git commit -qm "Sam: add s" && git push -q'`.
  Output shows real-looking `https://github.com/...` URLs. Don't use `as` or `ghrepo` in visible blocks.
- Visible blocks should show what a learner would type. Files can be made with `echo`, `printf`,
  `cat > file <<'EOF'` heredocs (supported), `sed -i`. Avoid interactive commands (`git add -p`
  without input, editors): show those in a plain ```console block (no `run`), with output you are
  certain of, or explain them in words.
- Commands that are meant to fail (a conflict, a rejected push) are fine: the real error shows.
- Commit ids in your prose MUST match the session output. Avoid quoting ids in prose; if you must,
  copy them from the output after running.
- Plain ```console blocks (no `run`) are for commands that can't run here (network, gh CLI against
  real GitHub, ssh-keygen output that includes random keys, OS installers). Keep their output
  minimal and certainly right, or show no output.
- ```yaml blocks: give a complete GitHub Actions workflow the meta word `workflow` (```yaml workflow)
  and `python3 tools/check-workflows.py src/pages/lessons/<slug>.mdx` lints it with actionlint; it must pass.
- Other languages (bash, python, json, ini for .gitconfig, gitignore, diff, markdown) are fine.

## Playgrounds and challenges: `<Lab>`

The playground runs `public/gitsim.js`, a model of Git in the browser, and draws the graph as a
railway map. Read the top of that file and its `World.prototype.api` (the goal helpers).

```mdx
<Lab title="A repository with two branches to explore"
  setup={['git init', 'echo "# Notes" > README.md', 'git add README.md', 'git commit -m "Start"', 'git switch -c idea']}
  intro="Optional first line shown in the terminal." />

<Lab id="b2-1" title="Fast-forward main"
  ask="Merge <b>feature</b> into <b>main</b> so that main moves forward with no merge commit."
  setup={[...]}
  goal={[
    ['main has feature\'s commits', 'g.ancestor("feature", "main")'],
    ['No merge commit was made', 'g.merges("main") === 0'],
  ]}
  hint="Switch to main, then git merge feature."
  solution={['git switch main', 'git merge feature']} />
```

- `id` is `<module>-<n>` (b2-1, b2-2 ...) for challenges; free playgrounds have no id.
- `setup` lines run silently before the learner starts (with author "You"; to make commits look
  like a teammate's, simulate them with `github commit ...`). Setup must not fail.
- Goals are `[label, JavaScript expression]`; `g` is the api: `g.head()` current branch or null,
  `g.detached()`, `g.has(b)`, `g.branches()`, `g.id(rev)`, `g.msg(rev)` full message, `g.msgs(rev)`
  first-parent subject lines newest first, `g.parents(rev)` count, `g.count(rev)` commits reachable,
  `g.only(a, b)` commits in a not in b, `g.ancestor(a, b)`, `g.same(a, b)`, `g.merges(rev)`,
  `g.linear(rev)`, `g.file(f)` working-tree text (no trailing newline) or null, `g.file(f, rev)` text
  in a commit, `g.staged(f)`, `g.clean()` (nothing changed or untracked), `g.cleanTracked()`,
  `g.untracked()`, `g.conflicts()`, `g.busy()` ('merge'/'rebase'/'cherry-pick'/'revert' or null),
  `g.tag(t)`, `g.tagMsg(t)`, `g.stashes()`, `g.upstream(b)`, `g.remote(name)`, `g.rb('origin/main')`,
  `g.config(k)`, `g.inited()`, and for the GitHub side: `g.gh(b)`, `g.ghHas(b)`, `g.ghCount(b)`,
  `g.ghMsgs(b)`, `g.ghFile(f, b)`, `g.ghTag(t)`, `g.ghBranches()`, `g.pushed(b)` (GitHub's b equals
  local b), `g.ghMerges(b)`, `g.ghAncestor(a, b)`.
- Goals must be false at the start and true after the solution; `node tools/check.mjs` (after a
  build) verifies this for every challenge, and also that every solution command succeeds. A
  solution step that is meant to stop (a merge or rebase that hits a conflict) starts with
  `#ok-fail ` (for example `#ok-fail git rebase origin/main`); the prefix is hidden from learners.
- In JSX attribute strings use single quotes for shell quoting inside (`hint="git commit -m 'Fix'"`),
  never `&quot;` and never `\"`. Inside the `{[...]}` arrays, normal JavaScript string rules apply
  (`'git commit -m "Fix"'`). `ask` may contain simple HTML (`<b>`, `<code>`).
- Interactive rebase in a solution: `'git rebase -i HEAD~3'` then a line
  `'todo: pick Add title | squash Fix typo | reword Add body New message here'` (actions followed by
  the commit's subject; for reword, the new message after the old subject is NOT supported: write
  `reword <id-or-subject>` and the subject is kept, so prefer squash/fixup/drop/reorder in goals).
  Learners use a todo editor in the page.

Playground commands: shell `echo "text" > f`, `echo "text" >> f`, `printf`, `cat`, `ls`, `rm`, `mv`,
`touch`, `cd`, `mkdir`, `pwd`, `sed -i 's/a/b/' f`, `clear`, and `&&` chains. Git: init, clone,
status (-s), add (., -A, -u, paths), rm (--cached), mv, commit (-m, -a, --amend, --no-edit,
--allow-empty, --fixup, --squash), log (--oneline, --all, --graph(text omitted), -n, --author,
--grep, --first-parent, --merges, --no-merges, --stat, -p, --reverse, ranges a..b a...b ^x, -- path),
show (rev, rev:path), diff (--staged, --cached, revs, a..b, a...b, --stat, --name-only, -- paths),
branch (list, -v, -vv, -a, -r, create [start], -d, -D, -m, -M, -f, --merged, --no-merged,
--show-current, -u/--set-upstream-to, --unset-upstream), switch (-c, -C, --detach, -, -f),
checkout (branch, -b, -B, rev = detached, -- paths, rev -- paths, --ours/--theirs during conflicts),
restore (--staged, --worktree, --source), clean (-n, -f, -d), merge (--no-ff, --ff-only, --squash,
--abort, --continue, -m, -X ours/theirs), rebase (upstream, --onto, -i, --autosquash, --continue,
--skip, --abort, --root), cherry-pick (revs, ranges, -x, -n, --continue, --skip, --abort, -m),
revert (--no-edit, -n, -m, --continue, --abort), reset (--soft, --mixed, --hard, paths), tag (list,
create, -a -m, -d, -f, -n), stash (push/save -m, -u, list, show, apply, pop, drop, clear, branch,
--index), reflog (HEAD or branch), remote (-v, add, remove, rename, set-url, get-url, show, prune),
fetch (--prune, --all), pull (--rebase, --no-rebase, --ff-only; divergent pulls fail with Git's
"Need to specify how to reconcile" error unless pull.rebase/pull.ff is configured), push (-u,
--force, --force-with-lease, --tags, --follow-tags, --delete, --all, src:dst), config (pull.rebase,
pull.ff, user.name, rebase.autosquash, fetch.prune...), rev-parse, merge-base (--is-ancestor),
cat-file -p, ls-files, describe. NOT supported (use real-git sessions instead): bisect, blame, grep,
shortlog, worktree, submodule, subtree, lfs, gc, hooks, format-patch/am/apply, notes, archive,
hash-object, update-ref, sparse-checkout, filter-repo, add -p (interactive).

GitHub simulation commands (usable in setup, solutions and by learners; each repository on "GitHub"
is drawn under the local graph):
`github create NAME` (empty repo https://github.com/you/NAME.git; `github create NAME --readme`
makes an initial commit), `github commit BRANCH "message" file=text other=text2` (Sam pushes a commit:
sets files; `file=-` deletes; text gets a newline; \n in text = new line), `github branch NAME [FROM]`,
`github merge BRANCH [into BASE] [--squash|--rebase] [--delete]` (merges a pull request on GitHub;
fails if it would conflict), `github delete-branch NAME`, `github tag NAME [BRANCH]`,
`github fork [owner/name]` (forks the current GitHub repo; the fork becomes the current one; refer
to the original with `github use owner/name`), `github repo owner/name` (another account's repo).
A learner clones with `git clone https://github.com/you/NAME.git` then `cd NAME`.

If you need a command the playground lacks, don't edit gitsim.js (it's shared): work around it and
mention it in your final report.

## Figures

Every lesson needs at least one figure, drawn by a Python script `tools/figs/<module>_<name>.py`
(e.g. `b2_merge.py`) with the helpers in `tools/figs/lib.py` (read it: Canvas, text, lines, box, rect,
arrow, pill, station, rail for commit graphs drawn as railway lines). Save as `<module>-<name>`
(e.g. `c.save('b2-merge')`) and show with `<Fig name="b2-merge" caption="..." />`.
Build: `python3 tools/figs/build.py b2` (only scripts starting with b2). Look at it:
`python3 tools/figs/preview.py b2-merge` and `... b2-merge dark`, then open the PNG in
/tmp/figprev/ with the Read tool. Fix overlaps and cut-off text; check both themes. Typical size
760 to 900 wide. Captions are HTML (may use `<code>`); no double quotes inside a caption.

## MDX traps

- Curly braces `{ }` and `<` in prose break the build: put code in backticks, write `&lt;` for a
  bare less-than in prose. `@{u}` and `HEAD@{1}` must be in backticks.
- Never put `\"` inside a component attribute. Use single quotes inside double-quoted attributes.
- Frontmatter values in double quotes must not contain double quotes.
- Tables need a header row and `| --- |` separator.
- Lists inside `<details>` need a blank line after `<summary>...</summary>`.

## Checking your work

1. `python3 tools/run-sessions.py src/pages/lessons/<slug>.mdx` (fills the output) and read the
   output: does it show what your prose says? Fix prose or commands until it does.
2. `python3 tools/figs/build.py <module prefix>` and preview the figures.
3. `/tmp/gitbuild.sh /tmp/gitbuild-<yourname>` builds the whole site in your own folder (never use
   another agent's folder). The build must succeed.
4. `node tools/check.mjs /tmp/gitbuild-<yourname>/dist <slug> [<slug> ...]` must report no problems.
5. `python3 tools/check-workflows.py src/pages/lessons/<slug>.mdx` if you show workflows.

Only create or edit: your own lessons in `src/pages/lessons/`, your own `tools/figs/<module>_*.py`
scripts and the SVGs they write, and your own `tools/sessions/<module>-*.sh` scripts. Don't edit
anything else (layouts, components, curriculum, gitsim.js, other lessons). Don't run git commands
in the site folder, don't push, don't publish.
