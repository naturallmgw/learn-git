# k6: put Mitu's tiny Git, mygit.py, in her home folder (the same code as the lesson's python block)
cat > mygit.py <<'PYEOF'
#!/usr/bin/env python3
"""mygit: a tiny Git in one file. Commands: init, hash-object, add, commit, log, cat-file."""
import hashlib, os, sys, time, zlib

GIT = '.git'

# ---- init: the folders and the HEAD file ----
def init():
    for d in ('objects', 'refs/heads', 'refs/tags'):
        os.makedirs(os.path.join(GIT, d), exist_ok=True)
    with open(os.path.join(GIT, 'HEAD'), 'w') as f:
        f.write('ref: refs/heads/main\n')
    print('Initialized empty mygit repository in', os.path.abspath(GIT))

# ---- objects: header + content, hashed with SHA-1, stored with zlib ----
def hash_object(data, kind='blob', write=True):
    full = kind.encode() + b' ' + str(len(data)).encode() + b'\0' + data
    sha = hashlib.sha1(full).hexdigest()
    if write:
        path = os.path.join(GIT, 'objects', sha[:2], sha[2:])
        if not os.path.exists(path):
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, 'wb') as f:
                f.write(zlib.compress(full))
    return sha

def read_object(sha):
    with open(os.path.join(GIT, 'objects', sha[:2], sha[2:]), 'rb') as f:
        full = zlib.decompress(f.read())
    header, _, data = full.partition(b'\0')
    kind, size = header.decode().split()
    assert int(size) == len(data), 'object is damaged'
    return kind, data

# ---- the index: our own simple text file, one "mode id path" per line ----
INDEX = os.path.join(GIT, 'mygit-index')

def read_index():
    entries = {}
    if os.path.exists(INDEX):
        for line in open(INDEX):
            mode, sha, path = line.rstrip('\n').split(' ', 2)
            entries[path] = (mode, sha)
    return entries

def write_index(entries):
    with open(INDEX, 'w') as f:
        for path in sorted(entries):
            f.write('%s %s %s\n' % (entries[path][0], entries[path][1], path))

def add(paths):
    entries = read_index()
    files = []
    for p in paths:
        if os.path.isdir(p):
            for root, dirs, names in os.walk(p):
                dirs[:] = [d for d in dirs if d != '.git']
                files += [os.path.join(root, n) for n in names]
        else:
            files.append(p)
    for path in files:
        path = os.path.normpath(path).replace(os.sep, '/')
        with open(path, 'rb') as f:
            sha = hash_object(f.read())
        mode = '100755' if os.access(path, os.X_OK) else '100644'
        entries[path] = (mode, sha)
    write_index(entries)

# ---- trees: one per folder; entries are "mode name\0" + 20 raw bytes ----
def write_tree(entries, prefix=''):
    here, subdirs = [], set()
    for path, (mode, sha) in entries.items():
        if not path.startswith(prefix):
            continue
        rest = path[len(prefix):]
        if '/' in rest:
            subdirs.add(rest.split('/')[0])
        else:
            here.append((rest, mode, sha))
    for d in subdirs:
        here.append((d, '40000', write_tree(entries, prefix + d + '/')))
    # Git sorts by name, comparing a folder's name as if it ended in "/"
    here.sort(key=lambda e: e[0] + ('/' if e[1] == '40000' else ''))
    data = b''.join(m.encode() + b' ' + n.encode() + b'\0' + bytes.fromhex(s)
                    for n, m, s in here)
    return hash_object(data, 'tree')

# ---- refs: HEAD names a branch; the branch file holds a commit id ----
def head_ref():
    with open(os.path.join(GIT, 'HEAD')) as f:
        return f.read().strip()[len('ref: '):]

def read_ref(ref):
    path = os.path.join(GIT, ref)
    return open(path).read().strip() if os.path.exists(path) else None

def whoami():
    name, email = 'Unknown', 'unknown@example.com'
    try:
        for line in open(os.path.expanduser('~/.gitconfig')):
            key, _, value = line.strip().partition(' = ')
            if key == 'name': name = value
            if key == 'email': email = value
    except OSError:
        pass
    return name, email

def now():
    if 'GIT_AUTHOR_DATE' in os.environ:          # like Git, let the clock be fixed
        return os.environ['GIT_AUTHOR_DATE'].lstrip('@')
    offset = -time.timezone if not time.localtime().tm_isdst else -time.altzone
    sign = '+' if offset >= 0 else '-'
    return '%d %s%02d%02d' % (time.time(), sign, abs(offset) // 3600, abs(offset) % 3600 // 60)

# ---- commit: a tree, parents, who and when, then the message ----
def commit(message):
    tree = write_tree(read_index())
    ref = head_ref()
    parent = read_ref(ref)
    name, email = whoami()
    lines = ['tree ' + tree]
    if parent:
        lines.append('parent ' + parent)
    who = '%s <%s> %s' % (name, email, now())
    lines += ['author ' + who, 'committer ' + who, '', message]
    sha = hash_object(('\n'.join(lines) + '\n').encode(), 'commit')
    os.makedirs(os.path.dirname(os.path.join(GIT, ref)), exist_ok=True)
    with open(os.path.join(GIT, ref), 'w') as f:
        f.write(sha + '\n')
    print('[%s%s %s] %s' % (ref.split('/')[-1], '' if parent else ' (root-commit)', sha[:7], message))

# ---- log: start at HEAD's branch and follow first parents ----
def log():
    sha = read_ref(head_ref())
    while sha:
        kind, data = read_object(sha)
        head, _, message = data.decode().partition('\n\n')
        fields = dict(l.split(' ', 1) for l in head.split('\n') if not l.startswith('parent'))
        print('commit', sha)
        print('Author:', fields['author'].rsplit(' ', 2)[0])
        print('\n    ' + message.strip().replace('\n', '\n    ') + '\n')
        parents = [l[7:] for l in head.split('\n') if l.startswith('parent ')]
        sha = parents[0] if parents else None

def cat_file(sha):
    kind, data = read_object(sha)
    if kind != 'tree':
        sys.stdout.write(data.decode())
        return
    while data:
        head, _, data = data.partition(b'\0')
        mode, name = head.decode().split(' ', 1)
        print('%06d %s %s\t%s' % (int(mode), 'tree' if mode == '40000' else 'blob', data[:20].hex(), name))
        data = data[20:]

if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit('usage: mygit.py init | hash-object [-w] FILE | add PATH... | commit -m MSG | log | cat-file ID')
    cmd, args = sys.argv[1], sys.argv[2:]
    if cmd == 'init': init()
    elif cmd == 'hash-object': print(hash_object(open(args[-1], 'rb').read(), write='-w' in args))
    elif cmd == 'add': add(args)
    elif cmd == 'commit': commit(args[args.index('-m') + 1])
    elif cmd == 'log': log()
    elif cmd == 'cat-file': cat_file(args[-1])
    else: sys.exit('mygit: unknown command ' + cmd)
PYEOF
