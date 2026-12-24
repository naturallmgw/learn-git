#!/usr/bin/env python3
"""Run every terminal session in the lessons with real Git and write the real output back.

A lesson shows a terminal session as a fenced block whose language is `console` and whose
meta starts with `run`:

    ```console run
    $ git init notes
    (output is filled in by this script)
    ```

Meta words (after `run`):
    new             start a fresh sandbox (the first run block of a lesson always does)
    setup=NAME      start a fresh sandbox and run tools/sessions/NAME.sh in it first (silently)
    before=NAME     run tools/sessions/NAME.sh silently in the current sandbox before this block
    seqedit=NAME    use tools/sessions/NAME.sh as the rebase todo editor (git rebase -i)
    edit=NAME       use tools/sessions/NAME.sh as the commit message editor
    show=N          keep only the first N lines of each command's output, then a "..." line

Lines starting with `$ ` are commands; a command ending in `\\` or opening a heredoc (<<'EOF')
continues on the next lines. Lines starting with `# ` above the first command are kept as comments; further down, write
a comment as `$ # text` (it runs as a shell comment and is shown as a comment).
Everything else is output, and is replaced.

Every lesson gets its own sandbox: a home folder for "Mitu Akter" (mitu@example.com) with
init.defaultBranch=main, and a fake GitHub: https://github.com/ is mapped to local bare
repositories under $SBX/gh/ (make one in a setup script with `ghrepo owner/name`). Each git
command moves the clock on one minute from 1 Jan 2026 09:00 +0600, so commit ids are stable.

    python3 tools/run-sessions.py [lesson.mdx ...]      run and rewrite (all lessons if none given)
    python3 tools/run-sessions.py --check [...]         fail if any written output is out of date
"""
import os, re, subprocess, sys, tempfile, shutil, glob, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LESSONS = os.path.join(ROOT, 'src', 'pages', 'lessons')
SESS = os.path.join(ROOT, 'tools', 'sessions')
FENCE = re.compile(r'^```console run([^\n]*)\n(.*?)^```[ \t]*$', re.M | re.S)

PRELUDE = r'''
export LC_ALL=C.UTF-8 LANG=C.UTF-8 TERM=dumb GIT_PAGER=cat PAGER=cat NO_COLOR=1
export HOME="$SBX/home/mitu" GIT_CONFIG_NOSYSTEM=1
export GIT_EDITOR=true
__clock() { local n; n=$(cat "$SBX/.n"); n=$((n+1)); echo $n > "$SBX/.n"; echo "@$((1767236400 + n*60)) +0600"; }
git() { local d; d=$(__clock); GIT_AUTHOR_DATE="$d" GIT_COMMITTER_DATE="$d" command git "$@"; }
ghrepo() { mkdir -p "$SBX/gh/$(dirname "$1")"; command git init -q --bare -b main "$SBX/gh/$1.git"; }
# as NAME EMAIL: run the rest of the line in that person's clone of a GitHub repository
as() { local who="$1" mail="$2" repo="$3"; shift 3; local d="$SBX/others/$who/$(basename "$repo")";
  if [ ! -d "$d" ]; then mkdir -p "$SBX/others/$who"; GIT_AUTHOR_NAME="$who" GIT_AUTHOR_EMAIL="$mail" GIT_COMMITTER_NAME="$who" GIT_COMMITTER_EMAIL="$mail" git clone -q "https://github.com/$repo.git" "$d" 2>/dev/null; fi
  ( cd "$d" && GIT_AUTHOR_NAME="$who" GIT_AUTHOR_EMAIL="$mail" GIT_COMMITTER_NAME="$who" GIT_COMMITTER_EMAIL="$mail" eval "$@" ) >/dev/null 2>&1; }
'''

def new_sandbox(name):
    # a fixed path per lesson, so paths that end up inside commits (merge messages) are the same every run
    sbx = os.path.join(tempfile.gettempdir(), 'bl-sbx', name)
    shutil.rmtree(sbx, ignore_errors=True)
    os.makedirs(sbx)
    os.makedirs(os.path.join(sbx, 'home', 'mitu'))
    os.makedirs(os.path.join(sbx, 'gh'))
    with open(os.path.join(sbx, '.n'), 'w') as f: f.write('0')
    with open(os.path.join(sbx, '.cwd'), 'w') as f: f.write(os.path.join(sbx, 'home', 'mitu'))
    with open(os.path.join(sbx, 'home', 'mitu', '.gitconfig'), 'w') as f:
        f.write('[user]\n\tname = Mitu Akter\n\temail = mitu@example.com\n[init]\n\tdefaultBranch = main\n'
                '[url "%s/gh/"]\n\tinsteadOf = https://github.com/\n[advice]\n\tdetachedHead = true\n'
                '[core]\n\tpager = cat\n[color]\n\tui = false\n' % sbx)
    return sbx

def run_script(sbx, body, env_extra=None):
    env = dict(os.environ)
    for k in list(env):
        if k.startswith('GIT_'): del env[k]
    env['SBX'] = sbx
    env.update(env_extra or {})
    script = PRELUDE + '\ncd "$(cat "$SBX/.cwd")"\n' + body + '\npwd > "$SBX/.cwd"\n'
    p = subprocess.run(['bash', '-c', script], env=env, stdin=subprocess.DEVNULL,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=120)
    return p.stdout.decode('utf8', 'replace'), p.returncode

def parse_block(body):
    """Return list of (comments, command_lines)."""
    lines = body.split('\n')
    if lines and lines[-1] == '': lines.pop()
    items, comments, i = [], [], 0
    while i < len(lines):
        l = lines[i]
        if l.startswith('$ '):
            cmd = [l]
            m = re.search(r"<<-?\s*'?\"?(\w+)'?\"?\s*$", l)
            if m:
                term = m.group(1); i += 1
                while i < len(lines):
                    cmd.append(lines[i])
                    if lines[i] == term: break
                    i += 1
            else:
                while cmd[-1].endswith('\\') and i + 1 < len(lines):
                    i += 1; cmd.append(lines[i])
            items.append((comments, cmd)); comments = []
        elif (l.startswith('# ') or l == '#') and not items:
            # comment lines are only recognised above the first command; later in a block,
            # write a comment as a command: `$ # like this` (shown as a comment)
            comments.append(l)
        i += 1
    return items

def normalise(out, sbx):
    out = out.replace(sbx + '/gh/', 'https://github.com/').replace(sbx + '/home/mitu', '/home/mitu').replace(sbx, '')
    out = re.sub(r'https://github.com/([\w.-]+/[\w.-]+?)(\.git)?/?(?=[\s\'"]|$)', lambda m: 'https://github.com/' + m.group(1) + '.git' if m.group(2) else 'https://github.com/' + m.group(1), out)
    # progress output uses \r to redraw a line (and \r plus spaces to clear it): show each
    # drawn part on its own line and drop the clearing ones
    lines = []
    for l in out.replace('\r\n', '\n').split('\n'):
        parts = l.split('\r')
        if len(parts) == 1: lines.append(l.rstrip()); continue
        lines += [p.rstrip() for p in parts if p.strip()]
    while lines and lines[-1] == '': lines.pop()
    return lines

def run_lesson(path, check=False):
    text = open(path, encoding='utf8').read()
    sbx = None
    pieces, last, report = [], 0, []
    for m in FENCE.finditer(text):
        meta = m.group(1).split()
        opts = dict(w.split('=', 1) if '=' in w else (w, True) for w in meta)
        if sbx is None or 'new' in opts or 'setup' in opts:
            if sbx: shutil.rmtree(sbx, ignore_errors=True)
            sbx = new_sandbox(os.path.basename(path).replace('.mdx', ''))
            if 'setup' in opts:
                out, rc = run_script(sbx, open(os.path.join(SESS, opts['setup'] + '.sh')).read() + '\n')
                if rc: raise SystemExit('%s: setup %s failed:\n%s' % (path, opts['setup'], out))
        if 'before' in opts:
            out, rc = run_script(sbx, open(os.path.join(SESS, opts['before'] + '.sh')).read() + '\n')
            if rc: raise SystemExit('%s: before=%s failed:\n%s' % (path, opts['before'], out))
        env = {}
        if 'seqedit' in opts: env['GIT_SEQUENCE_EDITOR'] = 'bash ' + os.path.join(SESS, opts['seqedit'] + '.sh')
        if 'edit' in opts: env['GIT_EDITOR'] = 'bash ' + os.path.join(SESS, opts['edit'] + '.sh')
        items = parse_block(m.group(2))
        script = ''
        for k, (_, cmd) in enumerate(items):
            c = '\n'.join(cmd)[2:]
            c = '\n'.join(l for l in c.split('\n'))
            script += "printf '\\n@@CMD%d@@\\n'\n%s\nprintf '\\n@@RC%d=%%s@@\\n' \"$?\"\n" % (k, c, k)
        if env:
            script = ''.join('export %s=%s\n' % (k, json.dumps(v)) for k, v in env.items()) + script
        out, rc = run_script(sbx, script)
        new = []
        for k, (comments, cmd) in enumerate(items):
            seg = out.split('@@CMD%d@@\n' % k, 1)[1].split('\n@@RC%d=' % k, 1)
            code = seg[1].split('@@', 1)[0]
            olines = normalise(seg[0], sbx)
            if 'show' in opts and len(olines) > int(opts['show']):
                olines = olines[:int(opts['show'])] + ['...']
            if code != '0': report.append('%s: exit %s: %s' % (os.path.basename(path), code, cmd[0]))
            new.extend(comments)
            new.extend(cmd)
            new.extend(olines)
        body = '\n'.join(new) + '\n'
        pieces.append(text[last:m.start(2)])
        pieces.append(body)
        last = m.end(2)
    pieces.append(text[last:])
    if sbx: shutil.rmtree(sbx, ignore_errors=True)
    newtext = ''.join(pieces)
    changed = newtext != text
    if not check and changed:
        open(path, 'w', encoding='utf8').write(newtext)
    return changed, report

def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    check = '--check' in sys.argv
    files = args or sorted(glob.glob(os.path.join(LESSONS, '*.mdx')))
    stale, allrep = [], []
    for f in files:
        ch, rep = run_lesson(f, check)
        allrep += rep
        if ch: stale.append(os.path.basename(f))
    for r in allrep: print('note:', r)
    if check:
        if stale: print('OUT OF DATE:', ', '.join(stale)); sys.exit(1)
        print('all %d lessons: session output matches real git' % len(files))
    else:
        print('rewrote %d of %d lessons' % (len(stale), len(files)))

if __name__ == '__main__':
    main()
