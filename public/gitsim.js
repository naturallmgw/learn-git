// Branch Line: a small Git simulator for the in-browser playgrounds.
// It models commits, branches, tags, HEAD, the staging area, the working tree, stash, reflog,
// merges (with a line-based three-way merge, so conflicts appear where real Git puts them),
// rebase (plain and interactive), cherry-pick, revert, reset, and a remote on "GitHub"
// that you can clone, fetch from, pull from and push to.
// It is a teaching model: output is close to Git's, not identical, and ids are short fake hashes.
// Works in the browser (window.GitSim) and in Node (module.exports) for the course's checks.
(function (root) {
  'use strict';

  // ---------- small helpers ----------
  function fnv(s, seed) {
    var h = seed >>> 0;
    for (var i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619) >>> 0; }
    return h;
  }
  function hash40(s) {
    var out = '', seed = 2166136261;
    for (var i = 0; i < 5; i++) { seed = fnv(s + i, seed + i * 7919); out += ('00000000' + seed.toString(16)).slice(-8); }
    return out;
  }
  function keys(o) { return Object.keys(o); }
  function clone(o) { var r = {}; for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) r[k] = o[k]; return r; }
  function sameTree(a, b) {
    var ka = keys(a), kb = keys(b);
    if (ka.length !== kb.length) return false;
    for (var i = 0; i < ka.length; i++) if (a[ka[i]] !== b[ka[i]]) return false;
    return true;
  }
  function union() {
    var s = {};
    for (var i = 0; i < arguments.length; i++) for (var k in arguments[i]) s[k] = 1;
    return keys(s).sort();
  }
  function lines(t) { if (t === undefined || t === null || t === '') return []; var a = t.split('\n'); if (a[a.length - 1] === '') a.pop(); return a; }
  function unlines(a) { return a.length ? a.join('\n') + '\n' : ''; }
  function plural(n, w) { return n + ' ' + w + (n === 1 ? '' : 's'); }

  // Longest common subsequence: list of [i, j] pairs of equal lines
  function lcs(a, b) {
    var n = a.length, m = b.length, dp = [], i, j;
    for (i = 0; i <= n; i++) { dp.push(new Array(m + 1).fill(0)); }
    for (i = n - 1; i >= 0; i--) for (j = m - 1; j >= 0; j--)
      dp[i][j] = a[i] === b[j] ? dp[i + 1][j + 1] + 1 : Math.max(dp[i + 1][j], dp[i][j + 1]);
    var out = []; i = 0; j = 0;
    while (i < n && j < m) {
      if (a[i] === b[j]) { out.push([i, j]); i++; j++; }
      else if (dp[i + 1][j] >= dp[i][j + 1]) i++; else j++;
    }
    return out;
  }

  // Three-way merge of one file's lines. Returns {lines, conflict}.
  function merge3lines(base, ours, theirs, labO, labT, favour) {
    var mo = {}, mt = {};
    lcs(base, ours).forEach(function (p) { mo[p[0]] = p[1]; });
    lcs(base, theirs).forEach(function (p) { mt[p[0]] = p[1]; });
    var out = [], conflict = false, i = 0, j = 0, k = 0;
    function chunk(bEnd, oEnd, tEnd) {
      var B = base.slice(i, bEnd), O = ours.slice(j, oEnd), T = theirs.slice(k, tEnd);
      var eq = function (x, y) { return x.length === y.length && x.every(function (v, n) { return v === y[n]; }); };
      if (eq(O, B)) out.push.apply(out, T);
      else if (eq(T, B)) out.push.apply(out, O);
      else if (eq(O, T)) out.push.apply(out, O);
      else if (favour === 'ours') out.push.apply(out, O);
      else if (favour === 'theirs') out.push.apply(out, T);
      else {
        conflict = true;
        out.push('<<<<<<< ' + labO); out.push.apply(out, O); out.push('=======');
        out.push.apply(out, T); out.push('>>>>>>> ' + labT);
      }
    }
    for (var b = 0; b < base.length; b++) {
      if (b < i) continue;
      if (mo[b] !== undefined && mt[b] !== undefined && mo[b] >= j && mt[b] >= k) {
        chunk(b, mo[b], mt[b]);
        out.push(base[b]);
        i = b + 1; j = mo[b] + 1; k = mt[b] + 1;
      }
    }
    chunk(base.length, ours.length, theirs.length);
    return { lines: out, conflict: conflict };
  }

  // Three-way merge of whole trees. Returns {tree, conflicts: [files]}
  function mergeTrees(base, ours, theirs, labO, labT, favour) {
    var tree = {}, conflicts = [];
    union(base, ours, theirs).forEach(function (f) {
      var b = base[f], o = ours[f], t = theirs[f];
      if (o === t) { if (o !== undefined) tree[f] = o; return; }
      if (b === o) { if (t !== undefined) tree[f] = t; return; }
      if (b === t) { if (o !== undefined) tree[f] = o; return; }
      if (o === undefined || t === undefined) {
        // modified on one side, deleted on the other
        conflicts.push(f); tree[f] = o !== undefined ? o : t; return;
      }
      var r = merge3lines(lines(b), lines(o), lines(t), labO, labT, favour);
      tree[f] = unlines(r.lines);
      if (r.conflict) conflicts.push(f);
    });
    return { tree: tree, conflicts: conflicts };
  }

  function diffText(name, a, b) {
    var A = lines(a), B = lines(b), out = [];
    out.push('diff --git a/' + name + ' b/' + name);
    if (a === undefined) out.push('new file');
    if (b === undefined) out.push('deleted file');
    out.push('--- ' + (a === undefined ? '/dev/null' : 'a/' + name));
    out.push('+++ ' + (b === undefined ? '/dev/null' : 'b/' + name));
    var m = lcs(A, B), i = 0, j = 0, body = [];
    m.concat([[A.length, B.length]]).forEach(function (p) {
      while (i < p[0]) body.push('-' + A[i++]);
      while (j < p[1]) body.push('+' + B[j++]);
      if (p[0] < A.length) { body.push(' ' + A[i]); i++; j++; }
    });
    out.push('@@ -' + (A.length ? 1 : 0) + ',' + A.length + ' +' + (B.length ? 1 : 0) + ',' + B.length + ' @@');
    return out.concat(body);
  }
  function diffTrees(a, b, only) {
    var out = [];
    union(a, b).forEach(function (f) {
      if (only && only.indexOf(f) < 0) return;
      if (a[f] !== b[f]) out = out.concat(diffText(f, a[f], b[f]));
    });
    return out;
  }
  function changedFiles(a, b) { return union(a, b).filter(function (f) { return a[f] !== b[f]; }); }
  // `--stat` lines like real Git: " file | 3 ++-" and a summary line
  function statLines(a, b, only) {
    var fs = changedFiles(a, b).filter(function (f) { return !only || only.indexOf(f) >= 0; });
    if (!fs.length) return [];
    var rows = fs.map(function (f) {
      var A = lines(a[f]), B = lines(b[f]), c = lcs(A, B).length;
      return { f: f, ins: B.length - c, del: A.length - c };
    });
    var wn = Math.max.apply(null, rows.map(function (x) { return x.f.length; }));
    var wc = String(Math.max.apply(null, rows.map(function (x) { return x.ins + x.del; }))).length;
    var big = Math.max.apply(null, rows.map(function (x) { return x.ins + x.del; }));
    var scale = big > 50 ? 50 / big : 1, I = 0, D = 0;
    var out = rows.map(function (x) {
      I += x.ins; D += x.del;
      var n = x.ins + x.del, pi = Math.round(x.ins * scale), pd = Math.round(x.del * scale);
      if (x.ins && !pi) pi = 1; if (x.del && !pd) pd = 1;
      var name = x.f + new Array(wn - x.f.length + 1).join(' ');
      var cnt = new Array(wc - String(n).length + 1).join(' ') + n;
      return ' ' + name + ' | ' + cnt + (n ? ' ' : '') + new Array(pi + 1).join('+') + new Array(pd + 1).join('-');
    });
    var sum = ' ' + fs.length + (fs.length === 1 ? ' file' : ' files') + ' changed';
    if (I || !D) sum += ', ' + I + (I === 1 ? ' insertion(+)' : ' insertions(+)');
    if (D) sum += ', ' + D + (D === 1 ? ' deletion(-)' : ' deletions(-)');
    return out.concat([sum]);
  }

  // ---------- the command-line tokenizer ----------
  function tokenize(s) {
    var out = [], cur = '', q = null, has = false;
    for (var i = 0; i < s.length; i++) {
      var c = s[i];
      if (q) {
        if (c === q) { q = null; continue; }
        if (c === '\\' && q === '"' && (s[i + 1] === '"' || s[i + 1] === '\\')) { cur += s[++i]; continue; }
        cur += c; continue;
      }
      if (c === '"' || c === "'") { q = c; has = true; continue; }
      if (c === ' ' || c === '\t') { if (cur || has) { out.push(cur); cur = ''; has = false; } continue; }
      if (c === '>') {
        if (cur || has) { out.push(cur); cur = ''; has = false; }
        if (s[i + 1] === '>') { out.push('>>'); i++; } else out.push('>');
        continue;
      }
      cur += c;
    }
    if (q) return null;
    if (cur || has) out.push(cur);
    return out;
  }
  function splitChain(s) {
    var parts = [], cur = '', q = null;
    for (var i = 0; i < s.length; i++) {
      var c = s[i];
      if (q) { if (c === q) q = null; cur += c; continue; }
      if (c === '"' || c === "'") { q = c; cur += c; continue; }
      if (c === '&' && s[i + 1] === '&') { parts.push(cur); cur = ''; i++; continue; }
      if (c === ';') { parts.push(cur); cur = ''; continue; }
      cur += c;
    }
    parts.push(cur);
    return parts.map(function (p) { return p.trim(); }).filter(Boolean);
  }

  // ---------- the world: one commit store shared by the local repo and "GitHub" ----------
  function World(opts) {
    opts = opts || {};
    this.commits = {};
    this.n = 0;
    this.remotes = {};        // url -> bare repo
    this.local = new Repo(this, 'local');
    this.local.inited = false;
    this.cwd = '~';           // '~' or '~/name'
    this.dirs = {};           // folder name -> true (a repo lives in one folder)
    this.user = opts.user || 'You';
  }
  World.prototype.newCommit = function (parents, msg, tree, author) {
    this.n++;
    var full = hash40(parents.join(',') + '\0' + msg + '\0' + JSON.stringify(tree) + '\0' + this.n);
    var id = full.slice(0, 7);
    while (this.commits[id]) { full = hash40(full); id = full.slice(0, 7); }
    this.commits[id] = { id: id, full: full, parents: parents.slice(), msg: msg, tree: clone(tree), author: author || this.user, t: this.n };
    return id;
  };
  World.prototype.repoAt = function () {
    var r = this.local;
    if (!r.inited) return null;
    var want = r.dir ? '~/' + r.dir : '~';
    return this.cwd === want ? r : null;
  };

  function Repo(world, name) {
    this.world = world; this.name = name;
    this.branches = {}; this.tags = {}; this.head = { ref: 'main' };
    this.index = {}; this.work = {};
    this.rb = {};              // remote-tracking branches: 'origin/main' -> id
    this.remotes = {};         // 'origin' -> url
    this.upstream = {};        // 'main' -> 'origin/main'
    this.reflog = [];          // newest first: {id, msg}
    this.blog = {};            // branch reflogs
    this.stash = [];
    this.state = null;         // merge / rebase / cherry-pick / revert in progress
    this.conflicts = [];
    this.ckind = {};
    this.config = {};
    this.prevBranch = null;
    this.origHead = null;
    this.bare = false;
    this.inited = true;
    this.dir = '';
  }

  // ---------- resolving names ----------
  Repo.prototype.C = function (id) { return this.world.commits[id]; };
  Repo.prototype.headId = function () { return this.head.ref ? this.branches[this.head.ref] : this.head.id; };
  Repo.prototype.headTree = function () { var h = this.headId(); return h ? this.C(h).tree : {}; };
  Repo.prototype.treeOf = function (id) { return id ? this.C(id).tree : {}; };
  Repo.prototype.ancestors = function (id) {
    var seen = {}, stack = id ? [id] : [];
    while (stack.length) {
      var c = stack.pop(); if (seen[c]) continue; seen[c] = true;
      var p = this.C(c).parents; for (var i = 0; i < p.length; i++) stack.push(p[i]);
    }
    return seen;
  };
  Repo.prototype.isAncestor = function (a, b) { return !!this.ancestors(b)[a]; };
  Repo.prototype.mergeBase = function (a, b) {
    var A = this.ancestors(a), B = this.ancestors(b), common = [];
    for (var k in A) if (B[k]) common.push(k);
    var self = this;
    var best = common.filter(function (c) {
      return !common.some(function (d) { return d !== c && self.isAncestor(c, d); });
    });
    best.sort(function (x, y) { return self.C(y).t - self.C(x).t; });
    return best[0] || null;
  };
  Repo.prototype.upstreamOf = function (b) { return this.upstream[b] || null; };
  Repo.prototype.resolveBase = function (name) {
    if (name === 'HEAD' || name === '@') return this.headId() || null;
    if (name === 'ORIG_HEAD') return this.origHead;
    if (name === 'MERGE_HEAD') return this.state && this.state.type === 'merge' ? this.state.theirs : null;
    var m = /^(.*)@\{(u|upstream)\}$/.exec(name);
    if (m) {
      var b = m[1] === '' || m[1] === 'HEAD' ? this.head.ref : m[1];
      var up = b && this.upstream[b];
      return up ? this.rb[up] || null : null;
    }
    m = /^(.*)@\{(\d+)\}$/.exec(name);
    if (m) {
      var log = m[1] === '' || m[1] === 'HEAD' ? this.reflog : this.blog[m[1]] || [];
      var e = log[+m[2]]; return e ? e.id : null;
    }
    if (this.branches[name] !== undefined) return this.branches[name];
    if (name.indexOf('refs/heads/') === 0 && this.branches[name.slice(11)]) return this.branches[name.slice(11)];
    if (this.tags[name]) return this.tags[name].id;
    if (name.indexOf('tags/') === 0 && this.tags[name.slice(5)]) return this.tags[name.slice(5)].id;
    if (this.rb[name]) return this.rb[name];
    if (name.indexOf('remotes/') === 0 && this.rb[name.slice(8)]) return this.rb[name.slice(8)];
    if (/^[0-9a-f]{4,40}$/.test(name)) {
      var hits = [], all = this.world.commits;
      for (var id in all) if (id.indexOf(name.slice(0, 7)) === 0 && all[id].full.indexOf(name) === 0 && this.visible(id)) hits.push(id);
      if (hits.length === 1) return hits[0];
    }
    return null;
  };
  // a commit is visible to this repo once it has been made or fetched here
  Repo.prototype.visible = function (id) {
    if (!this._known) this._known = {};
    return !!this._known[id] || this.bare;
  };
  Repo.prototype.know = function (id) {
    if (!this._known) this._known = {};
    var a = this.ancestors(id); for (var k in a) this._known[k] = true;
  };
  Repo.prototype.resolve = function (rev) {
    if (!rev) return null;
    var m = /^(.+?)((?:[~^]\d*)*)$/.exec(rev);
    if (!m) return null;
    var id = this.resolveBase(m[1]);
    if (!id) return null;
    var ops = m[2].match(/[~^]\d*/g) || [];
    for (var i = 0; i < ops.length; i++) {
      var op = ops[i][0], n = ops[i].length > 1 ? +ops[i].slice(1) : 1;
      if (op === '~') { for (var s = 0; s < n; s++) { var p = this.C(id).parents[0]; if (!p) return null; id = p; } }
      else { if (n === 0) continue; var q = this.C(id).parents[n - 1]; if (!q) return null; id = q; }
    }
    return id;
  };
  Repo.prototype.refsAt = function (id) {
    var out = [], self = this;
    keys(this.branches).sort().forEach(function (b) { if (self.branches[b] === id) out.push(b); });
    return out;
  };

  // ---------- state of the working tree ----------
  Repo.prototype.staged = function () { return changedFiles(this.headTree(), this.index); };
  Repo.prototype.unstaged = function () {
    var self = this;
    return keys(this.index).filter(function (f) { return self.work[f] !== self.index[f]; }).sort();
  };
  Repo.prototype.untracked = function () {
    var self = this;
    return keys(this.work).filter(function (f) { return self.index[f] === undefined; }).sort();
  };
  Repo.prototype.isClean = function () { return !this.staged().length && !this.unstaged().length; };

  // move HEAD (and the branch it points to)
  Repo.prototype.moveHead = function (id, msg) {
    if (this.head.ref) {
      this.branches[this.head.ref] = id;
      (this.blog[this.head.ref] = this.blog[this.head.ref] || []).unshift({ id: id, msg: msg });
    } else this.head.id = id;
    this.reflog.unshift({ id: id, msg: msg });
    if (id) this.know(id);
  };
  Repo.prototype.logRef = function (id, msg) { this.reflog.unshift({ id: id, msg: msg }); };

  // update working tree and index from the HEAD tree to a new tree, keeping local changes
  // where Git would. Returns null on success or an error message.
  Repo.prototype.switchTree = function (to, force) {
    var from = this.headTree(), self = this, bad = [], badU = [];
    if (!force) {
      union(from, to, this.work, this.index).forEach(function (f) {
        if (from[f] === to[f]) return;
        var dirty = self.work[f] !== from[f] || self.index[f] !== from[f];
        if (self.index[f] === undefined && self.work[f] !== undefined && from[f] === undefined) {
          if (to[f] !== undefined && to[f] !== self.work[f]) badU.push(f);
          return;
        }
        if (dirty && !(self.work[f] === to[f] && self.index[f] === to[f])) bad.push(f);
      });
      if (bad.length) return 'error: Your local changes to the following files would be overwritten by checkout:\n\t' + bad.join('\n\t') + '\nPlease commit your changes or stash them before you switch branches.\nAborting';
      if (badU.length) return 'error: The following untracked working tree files would be overwritten by checkout:\n\t' + badU.join('\n\t') + '\nPlease move or remove them before you switch branches.\nAborting';
    }
    union(from, to).forEach(function (f) {
      if (from[f] === to[f] && !force) return;
      if (to[f] === undefined) { delete self.work[f]; delete self.index[f]; }
      else { self.work[f] = to[f]; self.index[f] = to[f]; }
    });
    if (force) {
      keys(this.index).forEach(function (f) { if (to[f] === undefined) { delete self.index[f]; delete self.work[f]; } });
    }
    return null;
  };

  Repo.prototype.makeCommit = function (msg, parents, tree) {
    var id = this.world.newCommit(parents, msg, tree || this.index, this.world.user);
    return id;
  };

  // ---------- output helpers ----------
  function Out() { this.lines = []; this.ok = true; }
  Out.prototype.p = function (s) { if (s === undefined) return; this.lines.push.apply(this.lines, String(s).split('\n')); };
  Out.prototype.err = function (s) { this.ok = false; this.p(s); };

  // ---------- the git commands ----------
  var G = {};

  function opts(args, spec) {
    // spec: { flags: ['-a','--all'], vals: ['-m'] }  returns {f:{}, v:{}, rest:[]}
    var f = {}, v = {}, rest = [], i = 0;
    var vals = spec.vals || [], flags = spec.flags || [];
    for (; i < args.length; i++) {
      var a = args[i];
      if (a === '--') { rest.push('--'); rest = rest.concat(args.slice(i + 1)); break; }
      var eq = a.indexOf('=');
      if (a.indexOf('--') === 0 && eq > 0 && vals.indexOf(a.slice(0, eq)) >= 0) { (v[a.slice(0, eq)] = v[a.slice(0, eq)] || []).push(a.slice(eq + 1)); continue; }
      if (vals.indexOf(a) >= 0) { (v[a] = v[a] || []).push(args[++i]); continue; }
      if (flags.indexOf(a) >= 0) { f[a] = true; continue; }
      // combined short flags like -am "msg"
      if (/^-[a-zA-Z]{2,}$/.test(a)) {
        var ok = true, last = null;
        for (var c = 1; c < a.length; c++) {
          var s = '-' + a[c];
          if (flags.indexOf(s) >= 0) f[s] = true;
          else if (vals.indexOf(s) >= 0 && c === a.length - 1) last = s;
          else ok = false;
        }
        if (ok) { if (last) (v[last] = v[last] || []).push(args[++i]); continue; }
      }
      if (/^-\d+$/.test(a)) { v['-n'] = [a.slice(1)]; continue; }
      if (a[0] === '-' && a.length > 1) return { bad: a };
      rest.push(a);
    }
    return { f: f, v: v, rest: rest };
  }
  function badOpt(o, a, cmd) { o.err('error: unknown option `' + a.replace(/^-+/, '') + "'\nusage: git " + cmd + ' ... (this playground knows the common options; see the lesson for what it supports)'); }

  G.init = function (r, args, o, w) {
    var name = args[0];
    if (w.local.inited) {
      o.p('Reinitialized existing Git repository');
      return;
    }
    var R = w.local;
    R.inited = true;
    R.head = { ref: w.local.config['init.defaultbranch'] || 'main' };
    if (name && name !== '.') { R.dir = name; w.dirs[name] = true; o.p('Initialized empty Git repository in ~/' + name + '/.git/'); }
    else { R.dir = w.cwd === '~' ? '' : w.cwd.slice(2); o.p('Initialized empty Git repository in ' + w.cwd + '/.git/'); }
  };

  G.status = function (r, args, o) {
    var short = args.indexOf('-s') >= 0 || args.indexOf('--short') >= 0;
    var st = r.staged(), un = r.unstaged(), ut = r.untracked(), ht = r.headTree();
    if (short) {
      union(ht, r.index, r.work).forEach(function (f) {
        var x = ' ', y = ' ';
        if (r.conflicts.indexOf(f) >= 0) { o.p((r.ckind[f] || 'UU') + ' ' + f); return; }
        if (r.index[f] === undefined && r.work[f] !== undefined && ht[f] === undefined) { o.p('?? ' + f); return; }
        if (ht[f] !== r.index[f]) x = ht[f] === undefined ? 'A' : r.index[f] === undefined ? 'D' : 'M';
        if (r.index[f] !== undefined && r.work[f] !== r.index[f]) y = r.work[f] === undefined ? 'D' : 'M';
        if (x !== ' ' || y !== ' ') o.p(x + y + ' ' + f);
      });
      return;
    }
    if (r.head.ref) o.p('On branch ' + r.head.ref); else o.p('HEAD detached at ' + r.head.id);
    if (r.state && r.state.type === 'rebase') o.p('You are currently rebasing branch \'' + r.state.branch + '\' on \'' + r.state.onto + '\'.\n  (fix conflicts and then run "git rebase --continue")\n  (use "git rebase --abort" to check out the original branch)');
    if (r.head.ref && r.upstream[r.head.ref]) {
      var up = r.upstream[r.head.ref], u = r.rb[up], h = r.headId();
      if (!u) o.p("Your branch is based on '" + up + "', but the upstream is gone.");
      else {
        var ah = countOnly(r, h, u), bh = countOnly(r, u, h);
        if (!ah && !bh) o.p("Your branch is up to date with '" + up + "'.");
        else if (ah && !bh) o.p("Your branch is ahead of '" + up + "' by " + plural(ah, 'commit') + '.\n  (use "git push" to publish your local commits)');
        else if (!ah && bh) o.p("Your branch is behind '" + up + "' by " + plural(bh, 'commit') + ', and can be fast-forwarded.\n  (use "git pull" to update your local branch)');
        else o.p("Your branch and '" + up + "' have diverged,\nand have " + ah + ' and ' + bh + ' different commits each, respectively.\n  (use "git pull" if you want to integrate the remote branch with yours)');
      }
    }
    if (!r.headId()) o.p('\nNo commits yet');
    if (r.state && r.state.type === 'merge') o.p(r.conflicts.length ? '\nYou have unmerged paths.\n  (fix conflicts and run "git commit")\n  (use "git merge --abort" to abort the merge)' : '\nAll conflicts fixed but you are still merging.\n  (use "git commit" to conclude merge)');
    if (r.state && (r.state.type === 'cherry-pick' || r.state.type === 'revert')) o.p('\nYou are currently ' + (r.state.type === 'revert' ? 'reverting' : 'cherry-picking') + ' commit ' + r.state.cur + '.\n  (fix conflicts and run "git ' + r.state.type + ' --continue")');
    var stagedNoConf = st.filter(function (f) { return r.conflicts.indexOf(f) < 0; });
    if (stagedNoConf.length) {
      o.p('\nChanges to be committed:\n  (use "git restore --staged <file>..." to unstage)');
      stagedNoConf.forEach(function (f) { o.p('\t' + (ht[f] === undefined ? 'new file:   ' : r.index[f] === undefined ? 'deleted:    ' : 'modified:   ') + f); });
    }
    if (r.conflicts.length) {
      o.p('\nUnmerged paths:\n  (use "git add <file>..." to mark resolution)');
      r.conflicts.forEach(function (f) { var k = r.ckind[f]; o.p('\t' + (k === 'UD' ? 'deleted by them: ' : k === 'DU' ? 'deleted by us:   ' : k === 'AA' ? 'both added:      ' : 'both modified:   ') + f); });
    }
    var unNo = un.filter(function (f) { return r.conflicts.indexOf(f) < 0; });
    if (unNo.length) {
      o.p('\nChanges not staged for commit:\n  (use "git add <file>..." to update what will be committed)\n  (use "git restore <file>..." to discard changes in working directory)');
      unNo.forEach(function (f) { o.p('\t' + (r.work[f] === undefined ? 'deleted:    ' : 'modified:   ') + f); });
    }
    if (ut.length) {
      o.p('\nUntracked files:\n  (use "git add <file>..." to include in what will be committed)');
      ut.forEach(function (f) { o.p('\t' + f); });
    }
    if (!st.length && !un.length && !r.conflicts.length) {
      if (ut.length) o.p('\nnothing added to commit but untracked files present (use "git add" to track)');
      else if (!r.headId()) o.p('nothing to commit (create/copy files and use "git add" to track)');
      else o.p('nothing to commit, working tree clean');
    } else if (!st.length && !r.conflicts.length) o.p('no changes added to commit (use "git add" and/or "git commit -a")');
  };
  function countOnly(r, a, b) { // commits reachable from a but not b
    var A = r.ancestors(a), B = r.ancestors(b), n = 0;
    for (var k in A) if (!B[k]) n++;
    return n;
  }

  function pathsMatch(r, spec) {
    // returns list of files matching a pathspec among work+index+head
    var all = union(r.work, r.index, r.headTree());
    if (spec === '.' || spec === '-A' || spec === '--all' || spec === '*') return all;
    if (spec.indexOf('*') >= 0) {
      var re = new RegExp('^' + spec.replace(/[.+?^${}()|[\]\\]/g, '\\$&').replace(/\*/g, '.*') + '$');
      return all.filter(function (f) { return re.test(f); });
    }
    return all.filter(function (f) { return f === spec || f.indexOf(spec.replace(/\/$/, '') + '/') === 0; });
  }

  G.add = function (r, args, o) {
    var x = opts(args, { flags: ['-A', '--all', '-u', '-p', '-v'] });
    if (x.bad) return badOpt(o, x.bad, 'add');
    var specs = x.rest.slice();
    if (x.f['-A'] || x.f['--all']) specs.push('.');
    if (x.f['-u']) specs.push('-u');
    if (x.f['-p']) { o.p('(The playground has no interactive mode. In a real terminal, git add -p asks about each change: y to stage it, n to skip it.)'); }
    if (!specs.length) { o.err('Nothing specified, nothing added.\nhint: Maybe you wanted to say \'git add .\'?'); return; }
    var self = r;
    for (var i = 0; i < specs.length; i++) {
      var s = specs[i];
      var fs = s === '-u' ? keys(r.index) : pathsMatch(r, s);
      if (!fs.length) { o.err("fatal: pathspec '" + s + "' did not match any files"); return; }
      fs.forEach(function (f) {
        if (self.work[f] === undefined) delete self.index[f]; else self.index[f] = self.work[f];
        var ci = self.conflicts.indexOf(f); if (ci >= 0) self.conflicts.splice(ci, 1);
      });
    }
  };

  G.rm = function (r, args, o) {
    var x = opts(args, { flags: ['--cached', '-r', '-f', '-q'] });
    if (x.bad) return badOpt(o, x.bad, 'rm');
    x.rest.forEach(function (s) {
      var fs = pathsMatch(r, s).filter(function (f) { return r.index[f] !== undefined; });
      if (!fs.length) { o.err("fatal: pathspec '" + s + "' did not match any files"); return; }
      fs.forEach(function (f) { delete r.index[f]; if (!x.f['--cached']) delete r.work[f]; o.p("rm '" + f + "'"); });
    });
  };
  G.mv = function (r, args, o) {
    var a = args[0], b = args[1];
    if (r.index[a] === undefined) { o.err('fatal: not under version control, source=' + a + ', destination=' + b); return; }
    r.work[b] = r.work[a]; delete r.work[a]; r.index[b] = r.index[a]; delete r.index[a];
  };

  G.commit = function (r, args, o) {
    var x = opts(args, { flags: ['-a', '--all', '--amend', '--no-edit', '--allow-empty', '-q', '-v'], vals: ['-m', '--message', '-C', '--fixup', '--squash'] });
    if (x.bad) return badOpt(o, x.bad, 'commit');
    var msgs = (x.v['-m'] || []).concat(x.v['--message'] || []);
    if (r.conflicts.length) { o.err('error: Committing is not possible because you have unmerged files.\nhint: Fix them up in the work tree, and then use \'git add/rm <file>\'\nhint: as appropriate to mark resolution and make a commit.\nfatal: Exiting because of an unresolved conflict.'); return; }
    if (x.f['-a'] || x.f['--all']) keys(r.index).forEach(function (f) { if (r.work[f] === undefined) delete r.index[f]; else r.index[f] = r.work[f]; });
    var msg = msgs.join('\n\n');
    if (x.v['--fixup']) { var fid = r.resolve(x.v['--fixup'][0]); if (!fid) { o.err('fatal: could not lookup commit ' + x.v['--fixup'][0]); return; } msg = 'fixup! ' + r.C(fid).msg.split('\n')[0]; }
    if (x.v['--squash']) { var sid = r.resolve(x.v['--squash'][0]); if (!sid) { o.err('fatal: could not lookup commit'); return; } msg = 'squash! ' + r.C(sid).msg.split('\n')[0] + (msg ? '\n\n' + msg : ''); }
    var head = r.headId();
    if (x.f['--amend']) {
      if (!head) { o.err('fatal: You have nothing to amend.'); return; }
      var hc = r.C(head);
      if (!msg) msg = hc.msg;
      var id = r.makeCommit(msg, hc.parents, r.index);
      r.origHead = head;
      r.moveHead(id, 'commit (amend): ' + msg.split('\n')[0]);
      o.p('[' + (r.head.ref || 'detached HEAD') + ' ' + id + '] ' + msg.split('\n')[0]);
      return;
    }
    var parents = head ? [head] : [];
    var st = r.state;
    if (st && st.type === 'merge') { parents.push(st.theirs); if (!msg) msg = st.msg; }
    if ((st && (st.type === 'cherry-pick' || st.type === 'revert')) && !msg) msg = st.msg;
    if (!msg) { o.err('Aborting commit due to empty commit message.\n(In the playground, give the message with -m "...", for example: git commit -m "Add title")'); return; }
    if (!x.f['--allow-empty'] && !(st && st.type === 'merge') && head && sameTree(r.index, r.headTree())) {
      o.err(r.untracked().length || r.unstaged().length ? 'no changes added to commit (use "git add" and/or "git commit -a")' : 'nothing to commit, working tree clean'); return;
    }
    if (!head && !keys(r.index).length && !x.f['--allow-empty']) { o.err('nothing to commit (create/copy files and use "git add" to track)'); return; }
    var nid = r.makeCommit(msg, parents, r.index);
    var root = !head;
    r.moveHead(nid, (st && st.type === 'merge' ? 'commit (merge): ' : root ? 'commit (initial): ' : 'commit: ') + msg.split('\n')[0]);
    if (st && st.type !== 'rebase') r.state = null;
    var ch = changedFiles(head ? r.C(head).tree : {}, r.index);
    o.p('[' + (r.head.ref || 'detached HEAD') + (root ? ' (root-commit)' : '') + ' ' + nid + '] ' + msg.split('\n')[0]);
    o.p(' ' + plural(ch.length, 'file') + ' changed');
  };

  function refLabel(r, id) {
    var parts = [];
    if (!r.head.ref && r.head.id === id) parts.push('HEAD');
    keys(r.branches).sort().forEach(function (b) {
      if (r.branches[b] === id) parts.push(r.head.ref === b ? 'HEAD -> ' + b : b);
    });
    keys(r.rb).sort().forEach(function (b) { if (r.rb[b] === id) parts.push(b); });
    keys(r.tags).sort().forEach(function (t) { if (r.tags[t].id === id) parts.push('tag: ' + t); });
    return parts.length ? ' (' + parts.join(', ') + ')' : '';
  }

  // commits reachable from includes, minus those reachable from excludes, newest first
  function walk(r, incl, excl, firstParent) {
    var ex = {};
    excl.forEach(function (e) { var a = r.ancestors(e); for (var k in a) ex[k] = 1; });
    var seen = {}, out = [], stack = incl.slice();
    while (stack.length) {
      var c = stack.pop(); if (!c || seen[c] || ex[c]) continue; seen[c] = 1; out.push(c);
      var ps = r.C(c).parents; if (firstParent) ps = ps.slice(0, 1);
      for (var i = 0; i < ps.length; i++) stack.push(ps[i]);
    }
    out.sort(function (a, b) { return r.C(b).t - r.C(a).t; });
    return out;
  }
  function parseRange(r, revs, o) {
    var incl = [], excl = [];
    for (var i = 0; i < revs.length; i++) {
      var s = revs[i], m;
      if ((m = /^(.*)\.\.\.(.*)$/.exec(s))) {
        var a = r.resolve(m[1] || 'HEAD'), b = r.resolve(m[2] || 'HEAD');
        if (!a || !b) { o.err("fatal: ambiguous argument '" + s + "': unknown revision"); return null; }
        incl.push(a, b); var mb = r.mergeBase(a, b); if (mb) excl.push(mb);
      } else if ((m = /^(.*)\.\.(.*)$/.exec(s))) {
        var x = r.resolve(m[1] || 'HEAD'), y = r.resolve(m[2] || 'HEAD');
        if (!x || !y) { o.err("fatal: ambiguous argument '" + s + "': unknown revision"); return null; }
        excl.push(x); incl.push(y);
      } else if (s[0] === '^') {
        var z = r.resolve(s.slice(1)); if (!z) { o.err("fatal: bad revision '" + s + "'"); return null; } excl.push(z);
      } else {
        var q = r.resolve(s); if (!q) { o.err("fatal: ambiguous argument '" + s + "': unknown revision or path not in the working tree."); return null; } incl.push(q);
      }
    }
    return { incl: incl, excl: excl };
  }

  G.log = function (r, args, o) {
    var x = opts(args, { flags: ['--oneline', '--graph', '--all', '--decorate', '--first-parent', '--stat', '--merges', '--no-merges', '-p', '--reverse'], vals: ['-n', '--max-count', '--author', '--grep'] });
    if (x.bad) return badOpt(o, x.bad, 'log');
    var revs = x.rest.filter(function (a) { return a !== '--'; });
    var paths = [];
    var dd = x.rest.indexOf('--');
    if (dd >= 0) { paths = x.rest.slice(dd + 1); revs = x.rest.slice(0, dd); }
    var range;
    if (x.f['--all']) {
      var inc = keys(r.branches).map(function (b) { return r.branches[b]; }).concat(keys(r.rb).map(function (b) { return r.rb[b]; }), keys(r.tags).map(function (t) { return r.tags[t].id; }));
      if (r.headId()) inc.push(r.headId());
      range = { incl: inc, excl: [] };
    } else if (revs.length) { range = parseRange(r, revs, o); if (!range) return; }
    else {
      if (!r.headId()) { o.err("fatal: your current branch '" + r.head.ref + "' does not have any commits yet"); return; }
      range = { incl: [r.headId()], excl: [] };
    }
    var list = walk(r, range.incl, range.excl, x.f['--first-parent']);
    if (x.f['--merges']) list = list.filter(function (c) { return r.C(c).parents.length > 1; });
    if (x.f['--no-merges']) list = list.filter(function (c) { return r.C(c).parents.length < 2; });
    if (x.v['--author']) list = list.filter(function (c) { return r.C(c).author.toLowerCase().indexOf(x.v['--author'][0].toLowerCase()) >= 0; });
    if (x.v['--grep']) list = list.filter(function (c) { return r.C(c).msg.indexOf(x.v['--grep'][0]) >= 0; });
    if (paths.length) list = list.filter(function (c) {
      var C = r.C(c), p = C.parents[0] ? r.C(C.parents[0]).tree : {};
      return paths.some(function (f) { return C.tree[f] !== p[f]; });
    });
    var n = x.v['-n'] || x.v['--max-count'];
    if (n) list = list.slice(0, +n[0]);
    if (x.f['--reverse']) list.reverse();
    if (x.f['--graph']) o.p('(The playground draws the graph above, so the text log here has no ASCII graph.)');
    list.forEach(function (c, i) {
      var C = r.C(c);
      if (x.f['--oneline']) { o.p(c + refLabel(r, c) + ' ' + C.msg.split('\n')[0]); return; }
      if (i) o.p('');
      o.p('commit ' + C.full + refLabel(r, c));
      if (C.parents.length > 1) o.p('Merge: ' + C.parents.join(' '));
      o.p('Author: ' + C.author);
      o.p('');
      C.msg.split('\n').forEach(function (l) { o.p('    ' + l); });
      if (x.f['--stat'] || x.f['-p']) {
        var pt = C.parents[0] ? r.C(C.parents[0]).tree : {};
        var ch = changedFiles(pt, C.tree);
        if (x.f['-p']) { o.p(''); o.p(diffTrees(pt, C.tree).join('\n')); }
        else { o.p(''); statLines(pt, C.tree).forEach(function (l) { o.p(l); }); }
      }
    });
  };

  G.show = function (r, args, o) {
    var x = opts(args, { flags: ['--stat', '--oneline'] });
    var rev = x.rest[0] || 'HEAD';
    var m = /^(.*):(.+)$/.exec(rev);
    if (m) {
      var cid = m[1] === '' ? null : r.resolve(m[1]);
      var tree = m[1] === '' ? r.index : cid ? r.C(cid).tree : null;
      if (!tree) { o.err("fatal: invalid object name '" + m[1] + "'."); return; }
      if (tree[m[2]] === undefined) { o.err("fatal: path '" + m[2] + "' does not exist in '" + m[1] + "'"); return; }
      o.p(tree[m[2]].replace(/\n$/, '')); return;
    }
    if (r.tags[rev] && r.tags[rev].msg) { o.p('tag ' + rev + '\nTagger: ' + r.world.user + '\n\n' + r.tags[rev].msg + '\n'); }
    var id = r.resolve(rev);
    if (!id) { o.err("fatal: ambiguous argument '" + rev + "': unknown revision or path not in the working tree."); return; }
    var C = r.C(id);
    if (x.f['--oneline']) o.p(id + refLabel(r, id) + ' ' + C.msg.split('\n')[0]);
    else {
      o.p('commit ' + C.full + refLabel(r, id));
      if (C.parents.length > 1) o.p('Merge: ' + C.parents.join(' '));
      o.p('Author: ' + C.author + '\n');
      C.msg.split('\n').forEach(function (l) { o.p('    ' + l); });
    }
    if (C.parents.length < 2) {
      var pt = C.parents[0] ? r.C(C.parents[0]).tree : {};
      o.p('');
      if (x.f['--stat']) statLines(pt, C.tree).forEach(function (l) { o.p(l); });
      else o.p(diffTrees(pt, C.tree).join('\n'));
    }
  };

  G.diff = function (r, args, o) {
    var x = opts(args, { flags: ['--staged', '--cached', '--stat', '--name-only', '--word-diff'] });
    if (x.bad) return badOpt(o, x.bad, 'diff');
    var rest = x.rest, paths = null, dd = rest.indexOf('--');
    if (dd >= 0) { paths = rest.slice(dd + 1); rest = rest.slice(0, dd); }
    var a, b;
    var revs = [];
    rest.forEach(function (s) {
      if (!paths && r.resolve(s) === null && /\.\.\.?/.test(s) === false && (r.work[s] !== undefined || r.index[s] !== undefined)) { paths = (paths || []).concat([s]); }
      else revs.push(s);
    });
    if (revs.length === 1 && /\.\./.test(revs[0])) {
      var mm = /^(.*?)(\.\.\.?)(.*)$/.exec(revs[0]);
      var ra = r.resolve(mm[1] || 'HEAD'), rb2 = r.resolve(mm[3] || 'HEAD');
      if (!ra || !rb2) { o.err("fatal: ambiguous argument '" + revs[0] + "'"); return; }
      if (mm[2] === '...') ra = r.mergeBase(ra, rb2);
      a = r.C(ra).tree; b = r.C(rb2).tree;
    } else if (revs.length === 2) {
      var i1 = r.resolve(revs[0]), i2 = r.resolve(revs[1]);
      if (!i1 || !i2) { o.err("fatal: ambiguous argument '" + (i1 ? revs[1] : revs[0]) + "': unknown revision or path not in the working tree."); return; }
      a = r.C(i1).tree; b = r.C(i2).tree;
    } else if (revs.length === 1) {
      var i3 = r.resolve(revs[0]);
      if (!i3) { o.err("fatal: ambiguous argument '" + revs[0] + "': unknown revision or path not in the working tree."); return; }
      a = r.C(i3).tree; b = x.f['--staged'] || x.f['--cached'] ? r.index : trackedWork(r);
    } else if (x.f['--staged'] || x.f['--cached']) { a = r.headTree(); b = r.index; }
    else { a = r.index; b = trackedWork(r); }
    if (x.f['--stat']) { statLines(a, b, paths).forEach(function (l) { o.p(l); }); return; }
    if (x.f['--name-only']) { changedFiles(a, b).filter(function (f) { return !paths || paths.indexOf(f) >= 0; }).forEach(function (f) { o.p(f); }); return; }
    var d = diffTrees(a, b, paths);
    if (d.length) o.p(d.join('\n'));
  };
  function trackedWork(r) { var t = {}; keys(r.index).forEach(function (f) { if (r.work[f] !== undefined) t[f] = r.work[f]; }); return t; }

  G.branch = function (r, args, o) {
    var x = opts(args, { flags: ['-d', '-D', '-m', '-M', '-a', '-r', '-v', '-vv', '-f', '--merged', '--no-merged', '--show-current', '--unset-upstream', '-c'], vals: ['-u', '--set-upstream-to'] });
    if (x.bad) return badOpt(o, x.bad, 'branch');
    var rest = x.rest, cur = r.head.ref;
    if (x.f['--show-current']) { if (cur) o.p(cur); return; }
    if (x.v['-u'] || x.v['--set-upstream-to']) {
      var up = (x.v['-u'] || x.v['--set-upstream-to'])[0], b0 = rest[0] || cur;
      if (!r.rb[up]) { o.err("fatal: the requested upstream branch '" + up + "' does not exist"); return; }
      r.upstream[b0] = up; o.p("branch '" + b0 + "' set up to track '" + up + "'."); return;
    }
    if (x.f['--unset-upstream']) { delete r.upstream[rest[0] || cur]; return; }
    if (x.f['-d'] || x.f['-D']) {
      if (!rest.length) { o.err('fatal: branch name required'); return; }
      rest.forEach(function (b) {
        if (x.f['-r']) { if (!r.rb[b]) { o.err("error: remote-tracking branch '" + b + "' not found"); return; } o.p('Deleted remote-tracking branch ' + b + ' (was ' + r.rb[b] + ').'); delete r.rb[b]; return; }
        if (r.branches[b] === undefined) { o.err("error: branch '" + b + "' not found"); return; }
        if (b === cur) { o.err("error: cannot delete branch '" + b + "' used by worktree at '~/project'"); return; }
        var tip = r.branches[b];
        var into = r.upstream[b] && r.rb[r.upstream[b]] ? r.rb[r.upstream[b]] : r.headId();
        if (!x.f['-D'] && !(r.isAncestor(tip, into) || (r.headId() && r.isAncestor(tip, r.headId())))) {
          o.err("error: the branch '" + b + "' is not fully merged.\nIf you are sure you want to delete it, run 'git branch -D " + b + "'"); return;
        }
        delete r.branches[b]; delete r.upstream[b]; delete r.blog[b];
        o.p('Deleted branch ' + b + ' (was ' + tip + ').');
      });
      return;
    }
    if (x.f['-m'] || x.f['-M']) {
      var from = rest.length > 1 ? rest[0] : cur, to = rest.length > 1 ? rest[1] : rest[0];
      if (!to) { o.err('fatal: branch name required'); return; }
      if (r.branches[from] === undefined && !(from === cur && !r.headId())) { o.err("error: refname refs/heads/" + from + " not found"); return; }
      if (r.branches[to] !== undefined && !x.f['-M']) { o.err("fatal: a branch named '" + to + "' already exists"); return; }
      if (r.branches[from] !== undefined) { r.branches[to] = r.branches[from]; delete r.branches[from]; }
      if (r.upstream[from]) { r.upstream[to] = r.upstream[from]; delete r.upstream[from]; }
      r.blog[to] = r.blog[from] || []; delete r.blog[from];
      if (cur === from) r.head = { ref: to };
      return;
    }
    if (rest.length && !x.f['-a'] && !x.f['-r'] && !x.f['--merged'] && !x.f['--no-merged']) {
      var name = rest[0];
      if (!validName(name)) { o.err("fatal: '" + name + "' is not a valid branch name"); return; }
      if (r.branches[name] !== undefined && !x.f['-f']) { o.err("fatal: a branch named '" + name + "' already exists"); return; }
      if (x.f['-f'] && name === cur) { o.err("fatal: cannot force update the current branch."); return; }
      var start = rest[1] ? r.resolve(rest[1]) : r.headId();
      if (!start) { o.err(rest[1] ? "fatal: not a valid object name: '" + rest[1] + "'" : "fatal: not a valid object name: '" + (cur || 'HEAD') + "'"); return; }
      r.branches[name] = start; r.know(start);
      r.blog[name] = [{ id: start, msg: 'branch: Created from ' + (rest[1] || 'HEAD') }];
      if (rest[1] && r.rb[rest[1]]) { r.upstream[name] = rest[1]; o.p("branch '" + name + "' set up to track '" + rest[1] + "'."); }
      return;
    }
    var names = [];
    if (!x.f['-r']) names = keys(r.branches).sort().map(function (b) { return [b, r.branches[b], false]; });
    if (x.f['-a'] || x.f['-r']) names = names.concat(keys(r.rb).sort().map(function (b) { return [(x.f['-a'] ? 'remotes/' : '') + b, r.rb[b], true]; }));
    if (x.f['--merged'] || x.f['--no-merged']) {
      var tgt = r.resolve(rest[0] || 'HEAD');
      names = names.filter(function (n) { var m = r.isAncestor(n[1], tgt); return x.f['--merged'] ? m : !m; });
    }
    if (!r.head.ref && r.headId() && !x.f['-r']) o.p('* (HEAD detached at ' + r.head.id + ')');
    names.forEach(function (n) {
      var star = !n[2] && n[0] === cur ? '* ' : '  ';
      var line = star + n[0];
      if (x.f['-v'] || x.f['-vv']) {
        var extra = '';
        if (x.f['-vv'] && !n[2] && r.upstream[n[0]]) {
          var up = r.upstream[n[0]], u = r.rb[up];
          var ah = u ? countOnly(r, n[1], u) : 0, bh = u ? countOnly(r, u, n[1]) : 0;
          var st = [];
          if (!u) st.push('gone'); else { if (ah) st.push('ahead ' + ah); if (bh) st.push('behind ' + bh); }
          extra = '[' + up + (st.length ? ': ' + st.join(', ') : '') + '] ';
        }
        line += ' ' + n[1] + ' ' + extra + r.C(n[1]).msg.split('\n')[0];
      }
      o.p(line);
    });
  };
  function validName(n) { return !!n && !/[\s~^:?*\[\\]|\.\.|^-|\/$|\.lock$|^\.|@\{/.test(n) && n !== 'HEAD'; }

  // switching branches / detaching
  function doSwitch(r, target, o, detach, label) {
    var isBranch = !detach && r.branches[target] !== undefined;
    var id = isBranch ? r.branches[target] : r.resolve(target);
    if (!id && !isBranch) return false;
    var fromName = r.head.ref || r.headId();
    if (isBranch && r.head.ref === target) { o.p("Already on '" + target + "'"); return true; }
    var e = r.switchTree(r.C(id).tree, false);
    if (e) { o.err(e); return true; }
    if (r.head.ref) r.prevBranch = r.head.ref;
    var ch = r.unstaged().concat(r.staged());
    if (isBranch) r.head = { ref: target }; else r.head = { id: id };
    r.logRef(id, 'checkout: moving from ' + fromName + ' to ' + target);
    ch.forEach(function (f) { o.p('M\t' + f); });
    if (isBranch) {
      o.p("Switched to branch '" + target + "'");
      var up = r.upstream[target];
      if (up && r.rb[up]) {
        var ah = countOnly(r, id, r.rb[up]), bh = countOnly(r, r.rb[up], id);
        if (!ah && !bh) o.p("Your branch is up to date with '" + up + "'.");
        else if (ah && !bh) o.p("Your branch is ahead of '" + up + "' by " + plural(ah, 'commit') + '.');
        else if (bh && !ah) o.p("Your branch is behind '" + up + "' by " + plural(bh, 'commit') + ', and can be fast-forwarded.');
        else o.p("Your branch and '" + up + "' have diverged.");
      }
    } else {
      o.p("Note: switching to '" + (label || target) + "'.\n\nYou are in 'detached HEAD' state. You can look around, make experimental\nchanges and commit them, and you can discard any commits you make in this\nstate without impacting any branches by switching back to a branch.\n\nIf you want to create a new branch to retain commits you create, you may\ndo so (now or later) by using -c with the switch command. Example:\n\n  git switch -c <new-branch-name>\n\nHEAD is now at " + id + ' ' + r.C(id).msg.split('\n')[0]);
    }
    return true;
  }
  function createAndSwitch(r, name, start, o, cmdName) {
    if (!validName(name)) { o.err("fatal: '" + name + "' is not a valid branch name"); return; }
    if (r.branches[name] !== undefined) { o.err("fatal: a branch named '" + name + "' already exists"); return; }
    var head = r.headId();
    if (!head && !start) { // unborn: just rename where HEAD points
      r.head = { ref: name }; o.p("Switched to a new branch '" + name + "'"); return;
    }
    var id = start ? r.resolve(start) : head;
    if (!id) { o.err("fatal: invalid reference: " + start); return; }
    var e = r.switchTree(r.C(id).tree, false);
    if (e) { o.err(e); return; }
    if (r.head.ref) r.prevBranch = r.head.ref;
    var from = r.head.ref || head;
    r.branches[name] = id;
    r.blog[name] = [{ id: id, msg: 'branch: Created from ' + (start || 'HEAD') }];
    r.head = { ref: name };
    r.logRef(id, 'checkout: moving from ' + from + ' to ' + name);
    if (start && r.rb[start]) { r.upstream[name] = start; o.p("branch '" + name + "' set up to track '" + start + "'."); }
    o.p("Switched to a new branch '" + name + "'");
  }
  // "git switch feature" when only origin/feature exists creates a tracking branch
  function dwim(r, name) {
    var hits = keys(r.rb).filter(function (b) { return b.split('/').slice(1).join('/') === name; });
    return hits.length === 1 ? hits[0] : null;
  }

  G.switch = function (r, args, o) {
    var x = opts(args, { flags: ['-c', '-C', '--detach', '-d', '-f', '--discard-changes', '--create', '-'] });
    if (x.bad) return badOpt(o, x.bad, 'switch');
    var rest = x.rest;
    if (x.f['-c'] || x.f['--create'] || x.f['-C']) {
      if (x.f['-C'] && r.branches[rest[0]] !== undefined && rest[0] !== r.head.ref) delete r.branches[rest[0]];
      return createAndSwitch(r, rest[0], rest[1], o);
    }
    if (x.f['-'] || rest[0] === '-') { if (!r.prevBranch) { o.err('fatal: invalid reference: @{-1}'); return; } rest = [r.prevBranch]; }
    if (!rest.length) { o.err('fatal: missing branch or commit argument'); return; }
    if (x.f['--detach'] || x.f['-d']) {
      if (!doSwitch(r, rest[0], o, true)) o.err("fatal: invalid reference: " + rest[0]);
      return;
    }
    if (r.branches[rest[0]] === undefined) {
      var up = dwim(r, rest[0]);
      if (up) return createAndSwitch(r, rest[0], up, o);
      if (r.resolve(rest[0])) { o.err('fatal: a branch is expected, got ' + (r.tags[rest[0]] ? "tag '" + rest[0] + "'" : "commit '" + rest[0] + "'") + '\nhint: If you want to detach HEAD at the commit, try again with the --detach option.'); return; }
      o.err('fatal: invalid reference: ' + rest[0]); return;
    }
    if (x.f['-f'] || x.f['--discard-changes']) { var t = r.C(r.branches[rest[0]]).tree; r.prevBranch = r.head.ref; r.head = { ref: rest[0] }; r.switchTree(t, true); r.work = clone(t); r.index = clone(t); o.p("Switched to branch '" + rest[0] + "'"); return; }
    doSwitch(r, rest[0], o, false);
  };

  G.checkout = function (r, args, o) {
    var x = opts(args, { flags: ['-b', '-B', '--detach', '-f', '--ours', '--theirs', '-'] });
    if (x.bad) return badOpt(o, x.bad, 'checkout');
    var rest = x.rest, dd = rest.indexOf('--');
    if (x.f['-b'] || x.f['-B']) {
      if (x.f['-B'] && r.branches[rest[0]] !== undefined && rest[0] !== r.head.ref) delete r.branches[rest[0]];
      return createAndSwitch(r, rest[0], rest[1], o);
    }
    if (x.f['-'] || rest[0] === '-') { if (!r.prevBranch) { o.err("error: pathspec '-' did not match any file(s) known to git"); return; } rest = [r.prevBranch]; }
    if (x.f['--ours'] || x.f['--theirs']) {
      var files = rest.filter(function (s) { return s !== '--'; });
      var st = r.state;
      if (!st || !st.oursTree) { o.err('error: --ours/--theirs only make sense during a merge with conflicts'); return; }
      files.forEach(function (f) { var t = x.f['--ours'] ? st.oursTree : st.theirsTree; if (t[f] === undefined) delete r.work[f]; else r.work[f] = t[f]; });
      return;
    }
    if (dd >= 0 || (rest.length === 1 && r.resolve(rest[0]) === null && r.branches[rest[0]] === undefined && !dwim(r, rest[0]))) {
      var src = dd > 0 ? rest[0] : null, paths = dd >= 0 ? rest.slice(dd + 1) : rest;
      var tree = src ? (r.resolve(src) ? r.C(r.resolve(src)).tree : null) : r.index;
      if (!tree) { o.err("fatal: invalid reference: " + src); return; }
      for (var i = 0; i < paths.length; i++) {
        var fs = paths[i] === '.' ? keys(tree) : [paths[i]];
        var miss = fs.filter(function (f) { return tree[f] === undefined; });
        if (miss.length) { o.err("error: pathspec '" + paths[i] + "' did not match any file(s) known to git"); return; }
        fs.forEach(function (f) { r.work[f] = tree[f]; if (src) r.index[f] = tree[f]; });
      }
      o.p('Updated ' + plural(paths.length, 'path') + (src ? ' from ' + src : ' from the index'));
      return;
    }
    if (!rest.length) { o.err('error: you must specify path(s) to restore'); return; }
    if (r.branches[rest[0]] === undefined && !x.f['--detach']) {
      var up = dwim(r, rest[0]);
      if (up) return createAndSwitch(r, rest[0], up, o);
    }
    if (!doSwitch(r, rest[0], o, !!x.f['--detach'] || r.branches[rest[0]] === undefined)) o.err("error: pathspec '" + rest[0] + "' did not match any file(s) known to git");
  };

  G.restore = function (r, args, o) {
    var x = opts(args, { flags: ['--staged', '-S', '--worktree', '-W', '--ours', '--theirs'], vals: ['--source', '-s'] });
    if (x.bad) return badOpt(o, x.bad, 'restore');
    var paths = x.rest.filter(function (p) { return p !== '--'; });
    if (!paths.length) { o.err('fatal: you must specify path(s) to restore'); return; }
    var staged = x.f['--staged'] || x.f['-S'], wt = x.f['--worktree'] || x.f['-W'] || !staged;
    var srcName = (x.v['--source'] || x.v['-s'] || [null])[0];
    var srcId = srcName ? r.resolve(srcName) : null;
    if (srcName && !srcId) { o.err("fatal: could not resolve " + srcName); return; }
    for (var i = 0; i < paths.length; i++) {
      var p = paths[i];
      var pool = union(r.work, r.index, r.headTree(), srcId ? r.C(srcId).tree : {});
      var fs = p === '.' ? pool : pool.filter(function (f) { return f === p; });
      if (!fs.length) { o.err("error: pathspec '" + p + "' did not match any file(s) known to git"); return; }
      fs.forEach(function (f) {
        if (staged) {
          var t = srcId ? r.C(srcId).tree : r.headTree();
          if (t[f] === undefined) delete r.index[f]; else r.index[f] = t[f];
        }
        if (wt) {
          var s = srcId ? r.C(srcId).tree : staged ? r.headTree() : r.index;
          if (!srcId && !staged && r.index[f] === undefined) return; // untracked files are left alone
          if (s[f] === undefined) delete r.work[f]; else r.work[f] = s[f];
        }
      });
    }
  };

  G.clean = function (r, args, o) {
    var x = opts(args, { flags: ['-f', '-n', '-d', '-x', '-fd', '-i'] });
    var ut = r.untracked();
    if (!x.f['-f'] && !x.f['-n'] && !x.f['-fd']) { o.err('fatal: clean.requireForce defaults to true and neither -i, -n, nor -f given; refusing to clean'); return; }
    ut.forEach(function (f) {
      if (x.f['-n']) o.p('Would remove ' + f);
      else { o.p('Removing ' + f); delete r.work[f]; }
    });
  };

  G.merge = function (r, args, o) {
    var x = opts(args, { flags: ['--no-ff', '--ff-only', '--abort', '--continue', '--squash', '--no-edit', '--ff'], vals: ['-m', '-X', '-s'] });
    if (x.bad) return badOpt(o, x.bad, 'merge');
    if (x.f['--abort']) {
      if (!r.state || r.state.type !== 'merge') { o.err('fatal: There is no merge to abort (MERGE_HEAD missing).'); return; }
      var t = r.headTree(); r.index = clone(t); var w = clone(t); r.untracked().forEach(function (f) { w[f] = r.work[f]; }); r.work = w;
      r.state = null; r.conflicts = []; return;
    }
    if (x.f['--continue']) return G.commit(r, [], o);
    if (r.state) { o.err('error: You have not concluded your ' + r.state.type + ' (' + (r.state.type === 'merge' ? 'MERGE_HEAD exists' : 'in progress') + ').\nPlease, commit your changes before you merge.\nfatal: Exiting because of unfinished ' + r.state.type + '.'); return; }
    var name = x.rest[0];
    if (!name) { var up = r.head.ref && r.upstream[r.head.ref]; if (!up) { o.err('fatal: No remote for the current branch.'); return; } name = up; }
    var theirs = r.resolve(name);
    if (!theirs) { o.err('merge: ' + name + ' - not something we can merge'); return; }
    var head = r.headId();
    var strat = (x.v['-X'] || [])[0];
    var res = mergeInto(r, head, theirs, name, x.f, (x.v['-m'] || [])[0], o, strat);
    return res;
  };
  // the heart of merge and pull
  function mergeInto(r, head, theirs, name, f, msg, o, strat) {
    if (!head) { // unborn branch: just take theirs
      r.switchTree(r.C(theirs).tree, false); r.moveHead(theirs, 'merge ' + name + ': Fast-forward'); o.p('Fast-forward'); return;
    }
    if (r.isAncestor(theirs, head)) { o.p('Already up to date.'); return; }
    var ff = r.isAncestor(head, theirs);
    if (ff && !f['--no-ff'] && !f['--squash']) {
      var e = r.switchTree(r.C(theirs).tree, false);
      if (e) { o.err(e.replace('checkout', 'merge').replace('switch branches', 'merge')); return; }
      r.origHead = head;
      o.p('Updating ' + head + '..' + theirs + '\nFast-forward');
      changedFiles(r.C(head).tree, r.C(theirs).tree).forEach(function (fl) { o.p(' ' + fl); });
      r.moveHead(theirs, 'merge ' + name + ': Fast-forward');
      return;
    }
    if (f['--ff-only']) { o.err('hint: Diverging branches can\'t be fast-forwarded, you need to either:\nhint:\nhint: \tgit merge --no-ff\nhint:\nhint: or:\nhint:\nhint: \tgit rebase\nhint:\nfatal: Not possible to fast-forward, aborting.'); return; }
    var dirty = r.staged().length || changedFiles(r.C(head).tree, r.C(theirs).tree).some(function (fl) { return r.work[fl] !== r.index[fl]; });
    if (dirty) { o.err('error: Your local changes to the following files would be overwritten by merge:\n\t' + r.unstaged().concat(r.staged()).join('\n\t') + '\nPlease commit your changes or stash them before you merge.\nAborting'); return; }
    var base = r.mergeBase(head, theirs);
    var bt = base ? r.C(base).tree : {}, ot = r.C(head).tree, tt = r.C(theirs).tree;
    // -X ours / -X theirs settle conflicting hunks in favour of one side; clean hunks still merge
    var m = mergeTrees(bt, ot, tt, 'HEAD', name, strat === 'ours' || strat === 'theirs' ? strat : null);
    var defMsg = msg || ("Merge " + (r.rb[name] ? "remote-tracking branch '" + name + "'" : "branch '" + name + "'") + (r.head.ref && r.head.ref !== 'main' && r.head.ref !== 'master' ? ' into ' + r.head.ref : ''));
    r.origHead = head;
    var untracked = {}; r.untracked().forEach(function (fl) { untracked[fl] = r.work[fl]; });
    var clash = r.untracked().filter(function (fl) { return m.tree[fl] !== undefined && m.tree[fl] !== r.work[fl]; });
    if (clash.length) { o.err('error: The following untracked working tree files would be overwritten by merge:\n\t' + clash.join('\n\t') + '\nPlease move or remove them before you merge.\nAborting'); return; }
    r.work = clone(m.tree); for (var k in untracked) if (r.work[k] === undefined) r.work[k] = untracked[k];
    r.index = clone(m.tree);
    if (m.conflicts.length) {
      m.conflicts.forEach(function (fl) { r.index[fl] = ot[fl]; r.ckind[fl] = ot[fl] === undefined ? 'DU' : tt[fl] === undefined ? 'UD' : bt[fl] === undefined ? 'AA' : 'UU'; });
      r.conflicts = m.conflicts.slice();
      if (f['--squash']) { o.p('Squash commit -- not updating HEAD'); m.conflicts.forEach(function (fl) { o.p('CONFLICT (content): Merge conflict in ' + fl); }); o.err('Automatic merge failed; fix conflicts and then commit the result.'); return; }
      r.state = { type: 'merge', theirs: theirs, msg: defMsg, oursTree: ot, theirsTree: tt };
      changedFiles(ot, m.tree).concat(m.conflicts).forEach(function (fl, i, a) { if (a.indexOf(fl) === i) o.p('Auto-merging ' + fl); });
      m.conflicts.forEach(function (fl) { o.p('CONFLICT (' + (bt[fl] !== undefined && (ot[fl] === undefined || tt[fl] === undefined) ? 'modify/delete' : bt[fl] === undefined ? 'add/add' : 'content') + '): Merge conflict in ' + fl); });
      o.err('Automatic merge failed; fix conflicts and then commit the result.');
      return;
    }
    if (f['--squash']) { o.p('Squash commit -- not updating HEAD\nAutomatic merge went well; stopped before committing as requested'); return; }
    var id = r.makeCommit(defMsg, [head, theirs], m.tree);
    r.moveHead(id, 'merge ' + name + ': Merge made by the \'ort\' strategy.');
    o.p("Merge made by the 'ort' strategy.");
    changedFiles(ot, m.tree).forEach(function (fl) { o.p(' ' + fl); });
  }

  // apply one commit's change on top of HEAD (cherry-pick / rebase pick / revert)
  // returns 'ok', 'empty' or 'conflict'
  function applyCommit(r, id, revert, mainline) {
    var C = r.C(id);
    var pIdx = (mainline || 1) - 1;
    var parentTree = C.parents[pIdx] ? r.C(C.parents[pIdx]).tree : {};
    var base = revert ? C.tree : parentTree, theirs = revert ? parentTree : C.tree;
    var ours = r.headTree();
    var m = mergeTrees(base, ours, theirs, 'HEAD', (revert ? 'parent of ' : '') + id + ' (' + C.msg.split('\n')[0] + ')');
    var untracked = {}; r.untracked().forEach(function (fl) { untracked[fl] = r.work[fl]; });
    r.work = clone(m.tree); for (var k in untracked) if (r.work[k] === undefined) r.work[k] = untracked[k];
    r.index = clone(m.tree);
    if (m.conflicts.length) {
      m.conflicts.forEach(function (f) { r.index[f] = ours[f]; });
      r.conflicts = m.conflicts.slice();
      r._lastConflicts = m.conflicts.slice();
      r._lastTrees = { oursTree: ours, theirsTree: theirs };
      return 'conflict';
    }
    if (sameTree(m.tree, ours)) return 'empty';
    return 'ok';
  }

  G['cherry-pick'] = function (r, args, o) {
    var x = opts(args, { flags: ['--continue', '--abort', '--skip', '-x', '--no-commit', '-n'], vals: ['-m'] });
    if (x.bad) return badOpt(o, x.bad, 'cherry-pick');
    return sequencer(r, 'cherry-pick', x, o);
  };
  G.revert = function (r, args, o) {
    var x = opts(args, { flags: ['--continue', '--abort', '--skip', '--no-edit', '--no-commit', '-n'], vals: ['-m'] });
    if (x.bad) return badOpt(o, x.bad, 'revert');
    return sequencer(r, 'revert', x, o);
  };
  function sequencer(r, type, x, o) {
    var st = r.state;
    if (x.f['--abort']) {
      if (!st || st.type !== type) { o.err('error: no ' + type + ' in progress'); return; }
      r.switchTree(r.C(st.orig).tree, true); r.index = clone(r.C(st.orig).tree);
      if (r.head.ref) r.branches[r.head.ref] = st.orig; else r.head.id = st.orig;
      r.state = null; r.conflicts = []; return;
    }
    if (x.f['--continue'] || x.f['--skip']) {
      if (!st || st.type !== type) { o.err('error: no ' + type + ' in progress'); return; }
      if (x.f['--skip']) { var ht = r.headTree(); r.index = clone(ht); r.work = clone(ht); r.conflicts = []; }
      else {
        if (r.conflicts.length) { o.err('error: Committing is not possible because you have unmerged files.\nfatal: ' + type + ' failed'); return; }
        if (!sameTree(r.index, r.headTree())) {
          var nid = r.makeCommit(st.msg, [r.headId()], r.index);
          r.moveHead(nid, type + ': ' + st.msg.split('\n')[0]);
          o.p('[' + (r.head.ref || 'detached HEAD') + ' ' + nid + '] ' + st.msg.split('\n')[0]);
        }
      }
      var todo = st.todo; r.state = null;
      return runSeq(r, type, todo, st.orig, x, o);
    }
    if (st) { o.err('error: ' + (st.type === 'rebase' ? 'a rebase' : 'a ' + st.type) + ' is already in progress'); return; }
    if (!r.isClean()) { o.err('error: your local changes would be overwritten by ' + type + '.\nhint: commit your changes or stash them to proceed.\nfatal: ' + type + ' failed'); return; }
    var ids = [];
    for (var i = 0; i < x.rest.length; i++) {
      var s = x.rest[i];
      if (/\.\./.test(s)) { var rg = parseRange(r, [s], o); if (!rg) return; ids = ids.concat(walk(r, rg.incl, rg.excl).reverse()); }
      else { var id = r.resolve(s); if (!id) { o.err('fatal: bad revision \'' + s + "'"); return; } ids.push(id); }
    }
    if (!ids.length) { o.err('usage: git ' + type + ' <commit>...'); return; }
    return runSeq(r, type, ids, r.headId(), x, o);
  }
  function runSeq(r, type, todo, orig, x, o) {
    todo = todo.slice();
    while (todo.length) {
      var id = todo.shift(), C = r.C(id);
      var ml = x.v && x.v['-m'] ? +x.v['-m'][0] : 0;
      if (C.parents.length > 1 && !ml) { o.err('error: commit ' + id + ' is a merge but no -m option was given.\nfatal: ' + type + ' failed'); return; }
      var res = applyCommit(r, id, type === 'revert', ml || 1);
      var msg = type === 'revert' ? 'Revert "' + C.msg.split('\n')[0] + '"\n\nThis reverts commit ' + C.full + '.' : C.msg + (x.f && x.f['-x'] ? '\n\n(cherry picked from commit ' + C.full + ')' : '');
      if (res === 'conflict') {
        r.state = { type: type, todo: todo, orig: orig, cur: id, msg: msg, oursTree: r._lastTrees.oursTree, theirsTree: r._lastTrees.theirsTree };
        r._lastConflicts.forEach(function (f) { o.p('Auto-merging ' + f + '\nCONFLICT (content): Merge conflict in ' + f); });
        o.err('error: could not ' + (type === 'revert' ? 'revert' : 'apply') + ' ' + id + '... ' + C.msg.split('\n')[0] + '\nhint: After resolving the conflicts, mark them with\nhint: "git add/rm <pathspec>", then run\nhint: "git ' + type + ' --continue".\nhint: You can instead skip this commit with "git ' + type + ' --skip".\nhint: To abort and get back to the state before "git ' + type + '",\nhint: run "git ' + type + ' --abort".');
        return;
      }
      if (x.f && (x.f['--no-commit'] || x.f['-n'])) { o.p('(changes applied and staged, not committed)'); continue; }
      if (res === 'empty') { o.p('The previous cherry-pick is now empty, possibly due to conflict resolution.\n(skipped ' + id + ')'); continue; }
      var nid = r.makeCommit(msg, [r.headId()], r.index);
      r.moveHead(nid, type + ': ' + msg.split('\n')[0]);
      o.p('[' + (r.head.ref || 'detached HEAD') + ' ' + nid + '] ' + msg.split('\n')[0]);
    }
  }

  // ---------- rebase ----------
  G.rebase = function (r, args, o, w) {
    var x = opts(args, { flags: ['--continue', '--abort', '--skip', '-i', '--interactive', '--autosquash', '--root'], vals: ['--onto'] });
    if (x.bad) return badOpt(o, x.bad, 'rebase');
    var st = r.state;
    if (x.f['--abort']) {
      if (!st || st.type !== 'rebase') { o.err('fatal: No rebase in progress?'); return; }
      r.head = { id: r.headId() };
      var t = r.C(st.origId).tree; r.index = clone(t); var wk = clone(t); r.untracked().forEach(function (f) { if (wk[f] === undefined && r.conflicts.indexOf(f) < 0) wk[f] = r.work[f]; }); r.work = wk;
      r.branches[st.branch] = st.origId; r.head = { ref: st.branch };
      r.logRef(st.origId, 'rebase (abort): returning to refs/heads/' + st.branch);
      r.state = null; r.conflicts = []; return;
    }
    if (x.f['--continue'] || x.f['--skip']) {
      if (!st || st.type !== 'rebase') { o.err('fatal: No rebase in progress?'); return; }
      if (x.f['--skip']) { var ht = r.headTree(); r.index = clone(ht); r.work = clone(ht); r.conflicts = []; }
      else {
        if (r.conflicts.length) { o.err('error: you must edit all merge conflicts and then\nmark them as resolved using git add'); return; }
        if (st.cur && !sameTree(r.index, r.headTree())) {
          if (st.curAction === 'edit') { /* edits already committed with --amend */ }
          var nid = r.makeCommit(st.curMsg, [r.headId()], r.index);
          r.moveHead(nid, 'rebase (continue): ' + st.curMsg.split('\n')[0]);
        }
      }
      st.cur = null;
      return rebaseRun(r, o);
    }
    if (st) { o.err('fatal: It seems that there is already a rebase-merge directory.\n(Finish it with git rebase --continue, or stop it with git rebase --abort.)'); return; }
    if (!r.head.ref) { o.err('fatal: You are not on a branch. (The playground only rebases branches.)'); return; }
    if (!r.isClean()) { o.err('error: cannot rebase: You have unstaged changes.\nerror: Please commit or stash them.'); return; }
    var upName = x.rest[0], branchName = x.rest[1];
    if (branchName) { var sw = new Out(); G.switch(r, [branchName], sw); if (!sw.ok) { o.err(sw.lines.join('\n')); return; } }
    if (!upName && !x.f['--root']) { upName = r.upstream[r.head.ref]; if (!upName) { o.err('There is no tracking information for the current branch.\nPlease specify which branch you want to rebase against.'); return; } }
    var head = r.headId();
    var up = x.f['--root'] ? null : r.resolve(upName);
    if (!x.f['--root'] && !up) { o.err('fatal: invalid upstream \'' + upName + "'"); return; }
    var onto = x.v['--onto'] ? r.resolve(x.v['--onto'][0]) : up;
    if (x.v['--onto'] && !onto) { o.err("fatal: Does not point to a valid commit '" + x.v['--onto'][0] + "'"); return; }
    var commits = walk(r, [head], up ? [up] : []).filter(function (c) { return r.C(c).parents.length < 2; }).reverse();
    // drop commits whose change is already upstream (same patch)
    if (up) {
      var upside = walk(r, [onto], [head]);
      commits = commits.filter(function (c) {
        var C = r.C(c), pt = C.parents[0] ? r.C(C.parents[0]).tree : {};
        var mine = JSON.stringify(diffTrees(pt, C.tree));
        return !upside.some(function (u) { var U = r.C(u); if (U.parents.length > 1) return false; var ut = U.parents[0] ? r.C(U.parents[0]).tree : {}; return JSON.stringify(diffTrees(ut, U.tree)) === mine; });
      });
    }
    var interactive = x.f['-i'] || x.f['--interactive'];
    if (!interactive && onto && r.isAncestor(onto, head) && walk(r, [head], [onto]).every(function (c) { return r.C(c).parents.length < 2; }) && (!up || r.isAncestor(up, head))) {
      if (r.mergeBase(head, onto) === onto) { o.p('Current branch ' + r.head.ref + ' is up to date.'); return; }
    }
    var todo = commits.map(function (c) { return { action: 'pick', id: c, msg: r.C(c).msg }; });
    if (x.f['--autosquash'] || (interactive && r.config['rebase.autosquash'] === 'true')) todo = autosquash(todo);
    var stObj = { type: 'rebase', branch: r.head.ref, origId: head, onto: x.v['--onto'] ? x.v['--onto'][0] : upName || 'root', ontoId: onto, todo: todo, done: [], cur: null };
    if (interactive) {
      var text = todo.map(function (t) { return t.action + ' ' + t.id + ' ' + t.msg.split('\n')[0]; }).join('\n');
      r.pendingTodo = stObj;
      o.editor = { kind: 'todo', text: text };
      o.p('(The rebase todo list is open. Change "pick" to reword, squash, fixup, edit or drop, reorder the lines, then press Save. In a real terminal this opens in your editor.)');
      return;
    }
    startRebase(r, stObj, o);
  };
  function autosquash(todo) {
    var out = todo.filter(function (t) { return !/^(fixup|squash)! /.test(t.msg); });
    todo.forEach(function (t) {
      var m = /^(fixup|squash)! (.*)$/.exec(t.msg.split('\n')[0]);
      if (!m) return;
      var tgtIdx = -1;
      out.forEach(function (u, i) { if (u.msg.split('\n')[0] === m[2]) tgtIdx = i; });
      var item = { action: m[1], id: t.id, msg: t.msg };
      if (tgtIdx < 0) out.push({ action: 'pick', id: t.id, msg: t.msg });
      else {
        var j = tgtIdx + 1; while (j < out.length && (out[j].action === 'fixup' || out[j].action === 'squash')) j++;
        out.splice(j, 0, item);
      }
    });
    return out;
  }
  function startRebase(r, st, o) {
    r.origHead = st.origId;
    r.head = { id: st.ontoId };
    if (st.ontoId) { var t = r.C(st.ontoId).tree; var ut = {}; r.untracked().forEach(function (f) { ut[f] = r.work[f]; }); r.index = clone(t); r.work = clone(t); for (var k in ut) if (r.work[k] === undefined) r.work[k] = ut[k]; }
    else { r.index = {}; r.work = {}; }
    r.logRef(st.ontoId, 'rebase (start): checkout ' + st.onto);
    r.state = st;
    rebaseRun(r, o);
  }
  function rebaseRun(r, o) {
    var st = r.state;
    while (st.todo.length) {
      var t = st.todo.shift(), C = r.C(t.id);
      if (t.action === 'drop') continue;
      if (t.action === 'squash' || t.action === 'fixup') {
        var prev = r.headId();
        if (!prev) { o.err("error: cannot '" + t.action + "' without a previous commit"); r.state = null; return; }
        var res0 = applyCommit(r, t.id, false, 1);
        var newMsg = t.action === 'squash' ? r.C(prev).msg + '\n\n' + (t.newMsg || C.msg) : r.C(prev).msg;
        if (t.action === 'squash' && t.newMsg && t.replaceMsg) newMsg = t.newMsg;
        if (res0 === 'conflict') { st.cur = t.id; st.curAction = t.action; st.curMsg = newMsg; conflictStop(r, t, o); return; }
        var sq = r.makeCommit(newMsg, r.C(prev).parents, r.index);
        r.head.id = sq; r.logRef(sq, 'rebase (' + t.action + '): ' + newMsg.split('\n')[0]); r.know(sq);
        continue;
      }
      var res = applyCommit(r, t.id, false, 1);
      var msg = t.action === 'reword' && t.newMsg ? t.newMsg : C.msg;
      if (res === 'conflict') { st.cur = t.id; st.curAction = t.action; st.curMsg = msg; conflictStop(r, t, o); return; }
      if (res === 'empty') { o.p('dropping ' + t.id + ' ' + C.msg.split('\n')[0] + ' -- patch contents already upstream'); continue; }
      var nid;
      if (!st.ontoId && !r.headId()) nid = r.makeCommit(msg, [], r.index);
      else nid = r.makeCommit(msg, [r.headId()], r.index);
      r.head.id = nid; r.logRef(nid, 'rebase (' + t.action + '): ' + msg.split('\n')[0]); r.know(nid);
      if (t.action === 'edit') {
        st.cur = null;
        o.p('Stopped at ' + nid + '...  ' + msg.split('\n')[0] + '\nYou can amend the commit now, with\n\n  git commit --amend\n\nOnce you are satisfied with your changes, run\n\n  git rebase --continue');
        return;
      }
    }
    var fin = r.headId();
    r.branches[st.branch] = fin;
    (r.blog[st.branch] = r.blog[st.branch] || []).unshift({ id: fin, msg: 'rebase (finish): refs/heads/' + st.branch + ' onto ' + st.ontoId });
    r.head = { ref: st.branch };
    r.logRef(fin, 'rebase (finish): returning to refs/heads/' + st.branch);
    r.state = null; r.conflicts = [];
    o.p('Successfully rebased and updated refs/heads/' + st.branch + '.');
  }
  function conflictStop(r, t, o) {
    var C = r.C(t.id);
    r._lastConflicts.forEach(function (f) { o.p('Auto-merging ' + f + '\nCONFLICT (content): Merge conflict in ' + f); });
    r.state.oursTree = r._lastTrees.oursTree; r.state.theirsTree = r._lastTrees.theirsTree;
    o.err('error: could not apply ' + t.id + '... ' + C.msg.split('\n')[0] + '\nhint: Resolve all conflicts manually, mark them as resolved with\nhint: "git add/rm <conflicted_files>", then run "git rebase --continue".\nhint: You can instead skip this commit: run "git rebase --skip".\nhint: To abort and get back to the state before "git rebase", run "git rebase --abort".');
  }
  // the learner saved the interactive todo list
  Repo.prototype.saveTodo = function (text, o) {
    var st = this.pendingTodo, r = this;
    this.pendingTodo = null;
    if (!st) { o.err('No rebase todo list is open.'); return; }
    var todo = [], bad = null;
    var actions = { p: 'pick', pick: 'pick', r: 'reword', reword: 'reword', s: 'squash', squash: 'squash', f: 'fixup', fixup: 'fixup', d: 'drop', drop: 'drop', e: 'edit', edit: 'edit' };
    text.split('\n').forEach(function (line) {
      line = line.trim(); if (!line || line[0] === '#') return;
      var m = /^(\S+)\s+(\S+)(?:\s+(.*))?$/.exec(line);
      if (!m || !actions[m[1]]) { bad = bad || line; return; }
      var id = r.resolve(m[2]);
      var rest = m[3] || '';
      if (!id || st.todo.every(function (t) { return t.id !== id; })) {
        // allow "pick <message>" by matching a commit message
        var want = (m[2] + ' ' + rest).trim();
        var hit = st.todo.filter(function (t) { return t.msg.split('\n')[0] === want; });
        if (hit.length !== 1) { bad = bad || line; return; }
        id = hit[0].id; rest = want;
      }
      var item = { action: actions[m[1]], id: id, msg: r.C(id).msg };
      if (item.action === 'reword' && rest && rest !== r.C(id).msg.split('\n')[0]) item.newMsg = rest;
      todo.push(item);
    });
    if (bad) { o.err('error: invalid line in the todo list: ' + bad); this.pendingTodo = st; o.editor = { kind: 'todo', text: text }; return; }
    if (!todo.length) { o.p('Nothing to do'); return; }
    st.todo = todo;
    startRebase(this, st, o);
  };

  G.reset = function (r, args, o) {
    var x = opts(args, { flags: ['--soft', '--mixed', '--hard', '--keep', '-q'] });
    if (x.bad) return badOpt(o, x.bad, 'reset');
    var rest = x.rest, dd = rest.indexOf('--');
    var paths = dd >= 0 ? rest.slice(dd + 1) : null;
    var revs = dd >= 0 ? rest.slice(0, dd) : rest;
    if (!paths && revs.length && r.resolve(revs[revs.length - 1]) === null && (r.index[revs[revs.length - 1]] !== undefined || r.headTree()[revs[revs.length - 1]] !== undefined || r.work[revs[revs.length - 1]] !== undefined)) {
      paths = [revs.pop()];
    }
    if (paths) {
      var src = revs[0] ? r.resolve(revs[0]) : r.headId();
      var t = src ? r.C(src).tree : {};
      paths.forEach(function (f) { if (t[f] === undefined) delete r.index[f]; else r.index[f] = t[f]; });
      o.p('Unstaged changes after reset:'); r.unstaged().forEach(function (f) { o.p('M\t' + f); });
      return;
    }
    var target = r.resolve(revs[0] || 'HEAD');
    if (!target) { o.err("fatal: ambiguous argument '" + revs[0] + "': unknown revision or path not in the working tree."); return; }
    var mode = x.f['--soft'] ? 'soft' : x.f['--hard'] ? 'hard' : 'mixed';
    var old = r.headId();
    if (r.state) { r.state = null; r.conflicts = []; }
    r.origHead = old;
    var T = r.C(target).tree;
    if (mode !== 'soft') r.index = clone(T);
    if (mode === 'hard') {
      var ut = {}; keys(r.work).forEach(function (f) { if (r.index[f] === undefined && (old ? r.C(old).tree[f] === undefined : true) && T[f] === undefined) ut[f] = r.work[f]; });
      r.work = clone(T); for (var k in ut) r.work[k] = ut[k];
    }
    r.moveHead(target, 'reset: moving to ' + (revs[0] || 'HEAD'));
    if (mode === 'hard') o.p('HEAD is now at ' + target + ' ' + r.C(target).msg.split('\n')[0]);
    else if (mode === 'mixed' && r.unstaged().length) { o.p('Unstaged changes after reset:'); r.unstaged().forEach(function (f) { o.p('M\t' + f); }); }
  };

  G.tag = function (r, args, o) {
    var x = opts(args, { flags: ['-a', '-d', '-l', '-f', '-n'], vals: ['-m'] });
    if (x.bad) return badOpt(o, x.bad, 'tag');
    if (x.f['-d']) { x.rest.forEach(function (t) { if (!r.tags[t]) { o.err("error: tag '" + t + "' not found."); return; } o.p("Deleted tag '" + t + "' (was " + r.tags[t].id + ')'); delete r.tags[t]; }); return; }
    if (!x.rest.length || x.f['-l']) { keys(r.tags).sort(cmpVer).forEach(function (t) { o.p(x.f['-n'] ? t + '\t' + (r.tags[t].msg || r.C(r.tags[t].id).msg.split('\n')[0]) : t); }); return; }
    var name = x.rest[0];
    if (!validName(name)) { o.err("fatal: '" + name + "' is not a valid tag name."); return; }
    if (r.tags[name] && !x.f['-f']) { o.err("fatal: tag '" + name + "' already exists"); return; }
    var id = r.resolve(x.rest[1] || 'HEAD');
    if (!id) { o.err('fatal: Failed to resolve \'' + (x.rest[1] || 'HEAD') + "' as a valid ref."); return; }
    var msg = x.v['-m'] ? x.v['-m'][0] : null;
    if (x.f['-a'] && !msg) { o.err('(In the playground, give an annotated tag its message with -m, for example: git tag -a v1.0 -m "First release")'); return; }
    r.tags[name] = { id: id, msg: msg };
  };
  function cmpVer(a, b) {
    var pa = a.replace(/^v/, '').split(/[.-]/), pb = b.replace(/^v/, '').split(/[.-]/);
    for (var i = 0; i < Math.max(pa.length, pb.length); i++) {
      var x = pa[i] || '', y = pb[i] || '';
      if (/^\d+$/.test(x) && /^\d+$/.test(y)) { if (+x !== +y) return +x - +y; }
      else if (x !== y) return x < y ? -1 : 1;
    }
    return 0;
  }

  G.stash = function (r, args, o) {
    var sub = args[0] && args[0][0] !== '-' ? args[0] : 'push';
    var rest = sub === args[0] ? args.slice(1) : args;
    var x = opts(rest, { flags: ['-u', '--include-untracked', '--index', '-p', '--keep-index'], vals: ['-m', '--message'] });
    if (x.bad) return badOpt(o, x.bad, 'stash');
    var head = r.headId();
    function ref(s) { var m = /^stash@\{(\d+)\}$/.exec(s || 'stash@{0}') || /^(\d+)$/.exec(s || ''); return m ? +m[1] : -1; }
    if (sub === 'push' || sub === 'save') {
      if (!head) { o.err('You do not have the initial commit yet'); return; }
      var ut = x.f['-u'] || x.f['--include-untracked'] ? r.untracked() : [];
      if (r.isClean() && !ut.length) { o.p('No local changes to save'); return; }
      var msg = (x.v['-m'] || x.v['--message'] || [null])[0];
      var savedWork = {}; keys(r.index).concat(ut).forEach(function (f) { if (r.work[f] !== undefined) savedWork[f] = r.work[f]; });
      keys(r.headTree()).forEach(function (f) { if (r.work[f] === undefined && r.index[f] !== undefined) { /* deleted */ } });
      var entry = { base: head, index: clone(r.index), work: savedWork, tracked: keys(r.index).concat(ut), branch: r.head.ref || '(no branch)', msg: msg ? 'On ' + (r.head.ref || '(no branch)') + ': ' + msg : 'WIP on ' + (r.head.ref || '(no branch)') + ': ' + head + ' ' + r.C(head).msg.split('\n')[0] };
      r.stash.unshift(entry);
      var t = r.headTree(); r.index = clone(t);
      var w = clone(t); keys(r.work).forEach(function (f) { if (r.index[f] === undefined && ut.indexOf(f) < 0 && w[f] === undefined) w[f] = r.work[f]; }); r.work = w;
      o.p('Saved working directory and index state ' + entry.msg);
      return;
    }
    if (sub === 'list') { r.stash.forEach(function (s, i) { o.p('stash@{' + i + '}: ' + s.msg); }); return; }
    if (sub === 'clear') { r.stash = []; return; }
    if (sub === 'show') { var si = ref(x.rest[0]); var s0 = r.stash[si]; if (!s0) { o.err('error: stash@{' + si + '} is not a valid reference'); return; } changedFiles(r.C(s0.base).tree, s0.work).forEach(function (f) { o.p(' ' + f); }); return; }
    if (sub === 'drop') { var di = ref(x.rest[0]); if (!r.stash[di]) { o.err('error: stash@{' + di + '} is not a valid reference'); return; } r.stash.splice(di, 1); o.p('Dropped stash@{' + di + '}'); return; }
    if (sub === 'pop' || sub === 'apply' || sub === 'branch') {
      var bname = null; if (sub === 'branch') { bname = x.rest.shift(); }
      var i = ref(x.rest[0]), s = r.stash[i];
      if (!s) { o.err(r.stash.length ? 'error: stash@{' + i + '} is not a valid reference' : 'error: No stash entries found.'); return; }
      if (sub === 'branch') { var ob = new Out(); createAndSwitch(r, bname, s.base, ob); o.p(ob.lines.join('\n')); if (!ob.ok) { o.ok = false; return; } }
      var cur = r.headTree();
      var stashTree = {}; var bt = r.C(s.base).tree;
      keys(bt).forEach(function (f) { stashTree[f] = bt[f]; });
      s.tracked.forEach(function (f) { if (s.work[f] === undefined) delete stashTree[f]; else stashTree[f] = s.work[f]; });
      var dirty = changedFiles(bt, stashTree).filter(function (f) { return r.work[f] !== cur[f] && r.work[f] !== undefined; });
      if (dirty.length) { o.err('error: Your local changes to the following files would be overwritten by merge:\n\t' + dirty.join('\n\t') + '\nPlease commit your changes or stash them before you merge.\nAborting'); return; }
      var m = mergeTrees(bt, trackedWork(r), stashTree, 'Updated upstream', 'Stashed changes');
      var before = clone(r.index);
      var untracked = {}; r.untracked().forEach(function (f) { untracked[f] = r.work[f]; });
      r.work = clone(m.tree); for (var k in untracked) if (r.work[k] === undefined) r.work[k] = untracked[k];
      keys(m.tree).forEach(function (f) { if (before[f] === undefined && cur[f] === undefined && bt[f] === undefined && s.index[f] !== undefined) r.index[f] = s.index[f]; });
      if (m.conflicts.length) {
        r.conflicts = m.conflicts.slice();
        m.conflicts.forEach(function (f) { o.p('Auto-merging ' + f + '\nCONFLICT (content): Merge conflict in ' + f); });
        o.err('The stash entry is kept in case you need it again.');
        return;
      }
      if (x.f['--index']) keys(s.index).forEach(function (f) { if (s.index[f] !== bt[f]) r.index[f] = s.index[f]; });
      var so = new Out(); G.status(r, [], so); o.p(so.lines.join('\n'));
      if (sub === 'pop' || sub === 'branch') { r.stash.splice(i, 1); o.p('Dropped stash@{' + i + '}'); }
      return;
    }
    o.err('error: unknown subcommand: ' + sub);
  };

  G.reflog = function (r, args, o) {
    var which = args[0] && args[0] !== 'show' ? args[0] : args[1];
    var log = which && which !== 'HEAD' ? r.blog[which] || [] : r.reflog;
    var label = which && which !== 'HEAD' ? which : 'HEAD';
    log.forEach(function (e, i) { o.p((e.id || '0000000') + refLabel(r, e.id) + ' ' + label + '@{' + i + '}: ' + e.msg); });
  };

  G['rev-parse'] = function (r, args, o) {
    var x = opts(args, { flags: ['--short', '--abbrev-ref', '--show-toplevel', '--git-dir', '--verify'] });
    if (x.f['--show-toplevel']) { o.p('/home/you/' + (r.dir || 'project')); return; }
    if (x.f['--git-dir']) { o.p('.git'); return; }
    x.rest.forEach(function (s) {
      if (x.f['--abbrev-ref'] && s === 'HEAD') { o.p(r.head.ref || 'HEAD'); return; }
      if (x.f['--abbrev-ref'] && /@\{(u|upstream)\}$/.test(s)) { var up = r.upstream[r.head.ref]; if (!up) { o.err('fatal: no upstream configured for branch \'' + r.head.ref + "'"); return; } o.p(up); return; }
      var id = r.resolve(s); if (!id) { o.err("fatal: ambiguous argument '" + s + "': unknown revision or path not in the working tree."); return; }
      o.p(x.f['--short'] ? id : r.C(id).full);
    });
  };
  G.describe = function (r, args, o) {
    var x = opts(args, { flags: ['--tags', '--always', '--long'] });
    var id = r.resolve(x.rest[0] || 'HEAD');
    if (!id) { o.err('fatal: Not a valid object name ' + (x.rest[0] || 'HEAD')); return; }
    var best = null;
    keys(r.tags).forEach(function (t) {
      if (!x.f['--tags'] && !r.tags[t].msg) return;
      var tid = r.tags[t].id;
      if (!r.isAncestor(tid, id)) return;
      var n = countOnly(r, id, tid);
      if (!best || n < best.n || (n === best.n && r.C(tid).t > r.C(best.id).t)) best = { t: t, n: n, id: tid };
    });
    if (!best) { if (x.f['--always']) { o.p(id); return; } o.err('fatal: No names found, cannot describe anything.' + (keys(r.tags).length && !x.f['--tags'] ? '\n(Only lightweight tags here: try git describe --tags)' : '')); return; }
    o.p(best.n || x.f['--long'] ? best.t + '-' + best.n + '-g' + id : best.t);
  };
  G['merge-base'] = function (r, args, o) {
    var x = opts(args, { flags: ['--is-ancestor'] });
    var a = r.resolve(x.rest[0]), b = r.resolve(x.rest[1]);
    if (!a || !b) { o.err('fatal: Not a valid object name ' + (a ? x.rest[1] : x.rest[0])); return; }
    if (x.f['--is-ancestor']) { if (!r.isAncestor(a, b)) o.ok = false; o.p(r.isAncestor(a, b) ? '(exit status 0: yes, it is an ancestor)' : '(exit status 1: no, it is not an ancestor)'); return; }
    var m = r.mergeBase(a, b); if (m) o.p(r.C(m).full);
  };
  G['cat-file'] = function (r, args, o) {
    var x = opts(args, { flags: ['-p', '-t', '-s'] });
    var id = r.resolve(x.rest[0]);
    if (!id) { o.err('fatal: Not a valid object name ' + x.rest[0]); return; }
    var C = r.C(id);
    if (x.f['-t']) { o.p('commit'); return; }
    o.p('tree ' + hash40('tree' + JSON.stringify(C.tree)));
    C.parents.forEach(function (p) { o.p('parent ' + r.C(p).full); });
    o.p('author ' + C.author + '\ncommitter ' + C.author + '\n\n' + C.msg);
  };
  G['ls-files'] = function (r, args, o) { keys(r.index).sort().forEach(function (f) { o.p(f); }); };
  function cfgKey(k) {
    if (!k || k[0] === '-') return k;
    var p = k.split('.'); if (p.length < 2) return k;
    p[0] = p[0].toLowerCase(); p[p.length - 1] = p[p.length - 1].toLowerCase(); return p.join('.');
  }
  G.config = function (r, args, o, w) {
    var a = args.filter(function (s) { return s !== '--global' && s !== '--local' && s !== '--system'; });
    if (a[0] === '--unset' || a[0] === '--get') a[1] = cfgKey(a[1]); else a[0] = cfgKey(a[0]);
    if (a[0] === '--get') a = a.slice(1);
    if (a[0] === '--list' || a[0] === '-l') { keys(r.config).forEach(function (k) { o.p(k + '=' + r.config[k]); }); return; }
    if (a[0] === '--unset') { delete r.config[a[1]]; return; }
    if (a.length === 1) { if (r.config[a[0]] !== undefined) o.p(r.config[a[0]]); else o.ok = false; return; }
    r.config[a[0]] = a[1];
    if (a[0] === 'user.name') w.user = a[1];
  };
  G.help = function (r, args, o) { o.p('This playground understands the everyday Git commands. Type "help" (without git) to see the list.'); };
  G.version = function (r, args, o) { o.p('git version 2.47 (Branch Line playground)'); };

  // ---------- remotes ----------
  G.remote = function (r, args, o, w) {
    var sub = args[0];
    if (!sub || sub === '-v') {
      keys(r.remotes).sort().forEach(function (n) { if (sub === '-v') { o.p(n + '\t' + r.remotes[n] + ' (fetch)'); o.p(n + '\t' + r.remotes[n] + ' (push)'); } else o.p(n); });
      return;
    }
    if (sub === 'add') {
      var name = args[1], url = args[2];
      if (!name || !url) { o.err('usage: git remote add <name> <url>'); return; }
      if (r.remotes[name]) { o.err('error: remote ' + name + ' already exists.'); return; }
      r.remotes[name] = url; return;
    }
    if (sub === 'remove' || sub === 'rm') {
      if (!r.remotes[args[1]]) { o.err("error: No such remote: '" + args[1] + "'"); return; }
      delete r.remotes[args[1]];
      keys(r.rb).forEach(function (b) { if (b.indexOf(args[1] + '/') === 0) delete r.rb[b]; });
      keys(r.upstream).forEach(function (b) { if (r.upstream[b].indexOf(args[1] + '/') === 0) delete r.upstream[b]; });
      return;
    }
    if (sub === 'rename') {
      var a = args[1], b = args[2];
      if (!r.remotes[a]) { o.err("error: No such remote: '" + a + "'"); return; }
      r.remotes[b] = r.remotes[a]; delete r.remotes[a];
      keys(r.rb).forEach(function (k) { if (k.indexOf(a + '/') === 0) { r.rb[b + k.slice(a.length)] = r.rb[k]; delete r.rb[k]; } });
      keys(r.upstream).forEach(function (k) { if (r.upstream[k].indexOf(a + '/') === 0) r.upstream[k] = b + r.upstream[k].slice(a.length); });
      return;
    }
    if (sub === 'set-url') { if (!r.remotes[args[1]]) { o.err("error: No such remote '" + args[1] + "'"); return; } r.remotes[args[1]] = args[2]; return; }
    if (sub === 'get-url') { if (!r.remotes[args[1]]) { o.err("error: No such remote '" + args[1] + "'"); return; } o.p(r.remotes[args[1]]); return; }
    if (sub === 'show') { var n2 = args[1] || 'origin'; o.p('* remote ' + n2 + '\n  Fetch URL: ' + r.remotes[n2] + '\n  Push  URL: ' + r.remotes[n2]); return; }
    if (sub === 'prune') return G.fetch(r, [args[1] || 'origin', '--prune'], o, w);
    o.err('error: unknown subcommand: ' + sub);
  };
  function remoteRepo(w, url) { return w.remotes[url] || w.remotes[url.replace(/\.git$/, '')] || w.remotes[url + '.git'] || null; }

  G.clone = function (r, args, o, w) {
    var url = args.filter(function (a) { return a[0] !== '-'; })[0], dir = args.filter(function (a) { return a[0] !== '-'; })[1];
    if (!url) { o.err('fatal: You must specify a repository to clone.'); return; }
    var R = remoteRepo(w, url);
    if (!R) { o.err("remote: Repository not found.\nfatal: repository '" + url + "' not found"); return; }
    if (w.local.inited) { o.err('(The playground holds one local repository, and you already have one here. Press Reset to start again.)'); return; }
    dir = dir || url.replace(/\/$/, '').split('/').pop().replace(/\.git$/, '');
    var L = w.local;
    L.inited = true; L.dir = dir; w.dirs[dir] = true;
    L.remotes.origin = url;
    o.p("Cloning into '" + dir + "'...");
    fetchInto(L, 'origin', R, new Out(), false);
    var hb = R.head.ref && R.branches[R.head.ref] ? R.head.ref : keys(R.branches)[0];
    if (hb) {
      L.branches[hb] = R.branches[hb]; L.upstream[hb] = 'origin/' + hb; L.head = { ref: hb };
      L.blog[hb] = [{ id: R.branches[hb], msg: 'clone: from ' + url }];
      var t = L.C(R.branches[hb]).tree; L.index = clone(t); L.work = clone(t); L.reflog = [{ id: R.branches[hb], msg: 'clone: from ' + url }];
      L.know(R.branches[hb]);
    } else o.p('warning: You appear to have cloned an empty repository.');
  };
  function fetchInto(r, name, R, o, prune) {
    var changed = [];
    keys(R.branches).sort().forEach(function (b) {
      var key = name + '/' + b, old = r.rb[key], nw = R.branches[b];
      if (old === nw) return;
      if (!old) changed.push(' * [new branch]      ' + b + ' -> ' + key);
      else if (r.isAncestor(old, nw)) changed.push('   ' + old + '..' + nw + '  ' + b + ' -> ' + key);
      else changed.push(' + ' + old + '...' + nw + ' ' + b + ' -> ' + key + '  (forced update)');
      r.rb[key] = nw; r.know(nw);
    });
    keys(R.tags).forEach(function (t) { if (!r.tags[t] && r.ancestors) { r.tags[t] = { id: R.tags[t].id, msg: R.tags[t].msg }; r.know(R.tags[t].id); changed.push(' * [new tag]         ' + t + ' -> ' + t); } });
    if (prune) keys(r.rb).forEach(function (k) {
      if (k.indexOf(name + '/') === 0 && R.branches[k.slice(name.length + 1)] === undefined) { changed.push(' - [deleted]         (none)     -> ' + k); delete r.rb[k]; }
    });
    if (changed.length) { o.p('From ' + r.remotes[name]); changed.forEach(function (c) { o.p(c); }); }
    return changed.length;
  }
  G.fetch = function (r, args, o, w) {
    var x = opts(args, { flags: ['--prune', '-p', '--all', '--tags', '-v'] });
    if (x.bad) return badOpt(o, x.bad, 'fetch');
    var names = x.f['--all'] ? keys(r.remotes) : [x.rest[0] || (r.head.ref && r.upstream[r.head.ref] ? r.upstream[r.head.ref].split('/')[0] : 'origin')];
    for (var i = 0; i < names.length; i++) {
      var name = names[i];
      if (!r.remotes[name]) { o.err("fatal: '" + name + "' does not appear to be a git repository\nfatal: Could not read from remote repository."); return; }
      var R = remoteRepo(w, r.remotes[name]);
      if (!R) { o.err("fatal: repository '" + r.remotes[name] + "' not found"); return; }
      fetchInto(r, name, R, o, x.f['--prune'] || x.f['-p'] || r.config['fetch.prune'] === 'true');
    }
  };
  G.pull = function (r, args, o, w) {
    var x = opts(args, { flags: ['--rebase', '-r', '--no-rebase', '--ff-only', '--no-ff', '--ff'] });
    if (x.bad) return badOpt(o, x.bad, 'pull');
    if (!r.head.ref) { o.err('You are not currently on a branch.'); return; }
    var up = r.upstream[r.head.ref], remote, branch;
    if (x.rest.length) { remote = x.rest[0]; branch = x.rest[1] || r.head.ref; }
    else if (up) { remote = up.split('/')[0]; branch = up.split('/').slice(1).join('/'); }
    else { o.err('There is no tracking information for the current branch.\nPlease specify which branch you want to merge with.\n\n    git pull <remote> <branch>\n\nIf you wish to set tracking information for this branch you can do so with:\n\n    git branch --set-upstream-to=origin/<branch> ' + r.head.ref); return; }
    var fo = new Out(); G.fetch(r, [remote], fo, w); o.p(fo.lines.join('\n')); if (!fo.ok) { o.ok = false; return; }
    var theirs = r.rb[remote + '/' + branch];
    if (!theirs) { o.err("fatal: couldn't find remote ref " + branch); return; }
    var head = r.headId();
    var rebase = x.f['--rebase'] || x.f['-r'] || (!x.f['--no-rebase'] && r.config['pull.rebase'] === 'true');
    var merge = x.f['--no-rebase'] || r.config['pull.rebase'] === 'false';
    var ffonly = x.f['--ff-only'] || r.config['pull.ff'] === 'only';
    if (head && !r.isAncestor(head, theirs) && !r.isAncestor(theirs, head) && !rebase && !merge && !ffonly && !x.f['--no-ff']) {
      o.err('hint: You have divergent branches and need to specify how to reconcile them.\nhint: You can do so by running one of the following commands sometime before\nhint: your next pull:\nhint:\nhint:   git config pull.rebase false  # merge\nhint:   git config pull.rebase true   # rebase\nhint:   git config pull.ff only       # fast-forward only\nhint:\nhint: You can replace "git config" with "git config --global" to set a default\nhint: preference for all repositories. You can also pass --rebase, --no-rebase,\nhint: or --ff-only on the command line to override the configured default per\nhint: invocation.\nfatal: Need to specify how to reconcile divergent branches.');
      return;
    }
    if (rebase) return G.rebase(r, [remote + '/' + branch], o, w);
    var f = {}; if (ffonly) f['--ff-only'] = true; if (x.f['--no-ff']) f['--no-ff'] = true;
    mergeInto(r, head, theirs, remote + '/' + branch, f, "Merge branch '" + branch + "' of " + r.remotes[remote].replace(/\.git$/, '') + (r.head.ref !== 'main' && r.head.ref !== 'master' ? ' into ' + r.head.ref : ''), o);
  };
  G.push = function (r, args, o, w) {
    var x = opts(args, { flags: ['-u', '--set-upstream', '-f', '--force', '--force-with-lease', '--tags', '--all', '-d', '--delete', '--follow-tags'] });
    if (x.bad) return badOpt(o, x.bad, 'push');
    var remote = x.rest[0], specs = x.rest.slice(1);
    if (!remote) {
      if (!r.head.ref) { o.err('fatal: You are not currently on a branch.'); return; }
      var up = r.upstream[r.head.ref];
      if (!up) {
        if (!keys(r.remotes).length) { o.err('fatal: No configured push destination.\nEither specify the URL from the command-line or configure a remote repository using\n\n    git remote add <name> <url>\n\nand then push using the remote name\n\n    git push <name>'); return; }
        o.err('fatal: The current branch ' + r.head.ref + ' has no upstream branch.\nTo push the current branch and set the remote as upstream, use\n\n    git push --set-upstream origin ' + r.head.ref + '\n');
        return;
      }
      remote = up.split('/')[0]; specs = [r.head.ref + ':' + up.split('/').slice(1).join('/')];
    }
    if (!r.remotes[remote]) { o.err("fatal: '" + remote + "' does not appear to be a git repository\nfatal: Could not read from remote repository.\n\nPlease make sure you have the correct access rights\nand the repository exists."); return; }
    var R = remoteRepo(w, r.remotes[remote]);
    if (!R) { o.err("remote: Repository not found.\nfatal: repository '" + r.remotes[remote] + "' not found"); return; }
    if (x.f['--all']) specs = keys(r.branches);
    if (!specs.length && !x.f['--tags']) { if (!r.head.ref) { o.err('fatal: You are not currently on a branch.'); return; } specs = [r.head.ref]; }
    var lines2 = [], rejected = false, any = false;
    var del = x.f['-d'] || x.f['--delete'];
    specs.forEach(function (sp) {
      var force = x.f['-f'] || x.f['--force'];
      if (sp[0] === '+') { force = true; sp = sp.slice(1); }
      var src = sp, dst = sp;
      if (sp.indexOf(':') >= 0) { src = sp.split(':')[0]; dst = sp.split(':')[1]; }
      var wantTag = /^refs\/tags\//.test(src) || /^refs\/tags\//.test(dst);
      src = src.replace(/^refs\/(heads|tags)\//, ''); dst = dst.replace(/^refs\/(heads|tags)\//, '');
      if (del || src === '') {
        if (R.tags[dst] && (wantTag || R.branches[dst] === undefined)) { delete R.tags[dst]; lines2.push(' - [deleted]         ' + dst); any = true; return; }
        if (R.branches[dst] === undefined) { o.err("error: unable to delete '" + dst + "': remote ref does not exist"); rejected = true; return; }
        delete R.branches[dst]; delete r.rb[remote + '/' + dst]; lines2.push(' - [deleted]         ' + dst); any = true; return;
      }
      if (r.tags[src] && !r.branches[src]) {
        if (R.tags[src]) {
          if (R.tags[src].id === r.tags[src].id) return;
          if (!force) { lines2.push(' ! [rejected]        ' + src + ' -> ' + src + ' (already exists)'); rejected = true; return; }
          var oldT = R.tags[src].id; R.tags[src] = { id: r.tags[src].id, msg: r.tags[src].msg };
          lines2.push(' + ' + oldT + '...' + r.tags[src].id + ' ' + src + ' -> ' + src + ' (forced update)'); any = true; return;
        }
        R.tags[src] = { id: r.tags[src].id, msg: r.tags[src].msg }; lines2.push(' * [new tag]         ' + src + ' -> ' + src); any = true; return;
      }
      var id = r.resolve(src);
      if (!id) { o.err('error: src refspec ' + src + ' does not match any\nerror: failed to push some refs to \'' + r.remotes[remote] + "'"); rejected = true; return; }
      var old = R.branches[dst];
      if (old === id) { return; }
      var lease = x.f['--force-with-lease'];
      if (old && !r.isAncestor(old, id)) {
        if (lease) {
          var exp = r.rb[remote + '/' + dst];
          if (exp !== old) { lines2.push(' ! [rejected]        ' + src + ' -> ' + dst + ' (stale info)'); rejected = true; return; }
        } else if (!force) {
          var known = r.ancestors(id)[old] || r.visible(old);
          lines2.push(' ! [rejected]        ' + src + ' -> ' + dst + (r.rb[remote + '/' + dst] === old || known ? ' (non-fast-forward)' : ' (fetch first)'));
          rejected = r.rb[remote + '/' + dst] === old || known ? 'nff' : 'fetch';
          return;
        }
      }
      R.branches[dst] = id;
      if (!R.head.ref || R.branches[R.head.ref] === undefined) R.head = { ref: dst };
      r.rb[remote + '/' + dst] = id;
      lines2.push(old ? (r.isAncestor(old, id) ? '   ' + old + '..' + id + '  ' + src + ' -> ' + dst : ' + ' + old + '...' + id + ' ' + src + ' -> ' + dst + ' (forced update)') : ' * [new branch]      ' + src + ' -> ' + dst);
      any = true;
      if ((x.f['-u'] || x.f['--set-upstream']) && r.branches[src] !== undefined) { r.upstream[src] = remote + '/' + dst; lines2.push("branch '" + src + "' set up to track '" + remote + '/' + dst + "'."); }
    });
    if (x.f['--tags'] || x.f['--follow-tags']) keys(r.tags).forEach(function (t) {
      if (x.f['--follow-tags'] && !r.tags[t].msg) return;
      if (!R.tags[t]) { R.tags[t] = { id: r.tags[t].id, msg: r.tags[t].msg }; lines2.push(' * [new tag]         ' + t + ' -> ' + t); any = true; }
    });
    if (lines2.length) { o.p('To ' + r.remotes[remote]); lines2.forEach(function (l) { o.p(l); }); }
    if (!any && !rejected) o.p('Everything up-to-date');
    if (rejected) {
      o.err("error: failed to push some refs to '" + r.remotes[remote] + "'");
      if (rejected === 'fetch') o.p('hint: Updates were rejected because the remote contains work that you do not\nhint: have locally. This is usually caused by another repository pushing to\nhint: the same ref. If you want to integrate the remote changes, use\nhint: \'git pull\' before pushing again.');
      else if (rejected === 'nff') o.p('hint: Updates were rejected because the tip of your current branch is behind\nhint: its remote counterpart. If you want to integrate the remote changes,\nhint: use \'git pull\' before pushing again.');
    }
  };

  // ---------- "GitHub": things that happen on the website or on a teammate's computer ----------
  // github create <name>                       make an empty repository at https://github.com/you/<name>.git
  // github commit <branch> "msg" [file=text]    someone pushes a commit to <branch> (text gets a newline)
  // github branch <name> [from]                  make a branch on GitHub
  // github merge <branch> [into <base>] [--squash|--rebase]   merge a pull request on GitHub
  // github delete-branch <name>
  // github fork <owner>/<name> | github repo <owner>/<name>   make another account's repository
  function GH(w, args, o) {
    var sub = args[0];
    var cur = w.ghRepo;
    function needRepo() { if (!cur) { o.err('(no GitHub repository yet: start with github create <name>)'); return false; } return true; }
    if (sub === 'create' || sub === 'repo') {
      var full = args[1] || 'you/project';
      if (full.indexOf('/') < 0) full = 'you/' + full;
      var url = 'https://github.com/' + full + '.git';
      var R = new Repo(w, full); R.bare = true; R.head = { ref: args.indexOf('--branch') > 0 ? args[args.indexOf('--branch') + 1] : 'main' };
      w.remotes[url] = R; w.ghRepo = R; w.ghUrl = url;
      if (args.indexOf('--readme') > 0) {
        var id = w.newCommit([], 'Initial commit', { 'README.md': '# ' + full.split('/')[1] + '\n' }, 'GitHub');
        R.branches.main = id;
      }
      o.p('(GitHub) Created ' + full + ' at ' + url);
      return;
    }
    if (sub === 'use') { var u2 = 'https://github.com/' + args[1] + '.git'; if (!w.remotes[u2]) { o.err('(no such repository on GitHub)'); return; } w.ghRepo = w.remotes[u2]; w.ghUrl = u2; return; }
    if (sub === 'fork') {
      var src = w.ghRepo, srcUrl = w.ghUrl, name = (args[1] || 'you/' + src.name.split('/')[1]);
      if (!needRepo()) return;
      var furl = 'https://github.com/' + name + '.git';
      var F = new Repo(w, name); F.bare = true; F.head = { ref: src.head.ref };
      F.branches = clone(src.branches); F.tags = {}; keys(src.tags).forEach(function (t) { F.tags[t] = src.tags[t]; });
      w.remotes[furl] = F; w.ghRepo = F; w.ghUrl = furl;
      o.p('(GitHub) Forked ' + src.name + ' to ' + name + ' (' + furl + '); upstream stays at ' + srcUrl);
      return;
    }
    if (!needRepo()) return;
    if (sub === 'commit') {
      var b = args[1], msg = args[2] || 'Update on GitHub', changes = args.slice(3);
      var parent = cur.branches[b] !== undefined ? cur.branches[b] : cur.branches[cur.head.ref];
      var tree = parent ? clone(w.commits[parent].tree) : {};
      changes.forEach(function (c) {
        var eq = c.indexOf('='); if (eq < 0) return;
        var f = c.slice(0, eq), v = c.slice(eq + 1);
        if (v === '-') delete tree[f]; else tree[f] = v.replace(/\\n/g, '\n') + '\n';
      });
      if (!changes.length) tree['CHANGELOG.md'] = (tree['CHANGELOG.md'] || '') + msg + '\n';
      var who = 'Sam';
      var nid = w.newCommit(parent ? [parent] : [], msg, tree, who);
      cur.branches[b] = nid;
      if (!cur.head.ref || cur.branches[cur.head.ref] === undefined) cur.head = { ref: b };
      o.p('(GitHub) ' + who + ' pushed ' + nid + ' "' + msg + '" to ' + b);
      return;
    }
    if (sub === 'branch') { var from = cur.branches[args[2] || cur.head.ref]; if (!from) { o.err('(no such branch on GitHub)'); return; } cur.branches[args[1]] = from; o.p('(GitHub) Created branch ' + args[1]); return; }
    if (sub === 'delete-branch') { delete cur.branches[args[1]]; o.p('(GitHub) Deleted branch ' + args[1]); return; }
    if (sub === 'tag') { var tid = cur.branches[args[2] || cur.head.ref]; cur.tags[args[1]] = { id: tid, msg: 'Release ' + args[1] }; o.p('(GitHub) Published release ' + args[1]); return; }
    if (sub === 'merge') {
      var head = args[1], into = args.indexOf('into') > 0 ? args[args.indexOf('into') + 1] : cur.head.ref || 'main';
      var how = args.indexOf('--squash') > 0 ? 'squash' : args.indexOf('--rebase') > 0 ? 'rebase' : 'merge';
      var h = cur.branches[head], base = cur.branches[into];
      if (!h || !base) { o.err('(GitHub) No such branch: ' + (!h ? head : into)); return; }
      var tmp = new Repo(w, 'tmp'); tmp.bare = true;
      if (tmp.isAncestor(h, base)) { o.p('(GitHub) Nothing to merge: ' + head + ' is already in ' + into); return; }
      var mb = tmp.mergeBase(base, h);
      var m = mergeTrees(mb ? w.commits[mb].tree : {}, w.commits[base].tree, w.commits[h].tree, into, head);
      if (m.conflicts.length) { o.err('(GitHub) This branch has conflicts that must be resolved: ' + m.conflicts.join(', ') + '. Update the branch on your computer, then push.'); return; }
      var pr = w.prn = (w.prn || 0) + 1;
      if (how === 'merge') { cur.branches[into] = w.newCommit([base, h], 'Merge pull request #' + pr + ' from ' + head + '\n\n' + w.commits[h].msg.split('\n')[0], m.tree, w.user); }
      else if (how === 'squash') { cur.branches[into] = w.newCommit([base], w.commits[h].msg.split('\n')[0] + ' (#' + pr + ')', m.tree, w.user); }
      else {
        var list = walk(tmp, [h], [base]).reverse(), tip = base;
        list.forEach(function (c) { var C = w.commits[c]; var pt = C.parents[0] ? w.commits[C.parents[0]].tree : {}; var mm = mergeTrees(pt, w.commits[tip].tree, C.tree, into, head); tip = w.newCommit([tip], C.msg, mm.tree, C.author); });
        cur.branches[into] = tip;
      }
      o.p('(GitHub) Pull request #' + pr + ' merged into ' + into + ' (' + (how === 'merge' ? 'merge commit' : how === 'squash' ? 'squash and merge' : 'rebase and merge') + ')');
      if (args.indexOf('--delete') > 0) { delete cur.branches[head]; o.p('(GitHub) Deleted branch ' + head); }
      return;
    }
    o.err('(unknown github command: ' + sub + ')');
  }

  // ---------- the shell around git ----------
  World.prototype.run = function (line) {
    var o = new Out();
    var parts = splitChain(line);
    for (var i = 0; i < parts.length; i++) {
      var oo = this.runOne(parts[i]);
      o.p(oo.lines.join('\n'));
      if (oo.editor) o.editor = oo.editor;
      if (!oo.ok) { o.ok = false; break; }
    }
    if (o.lines.length === 1 && o.lines[0] === '') o.lines = [];
    return o;
  };
  World.prototype.runOne = function (line) {
    var o = new Out(), w = this;
    var t = tokenize(line);
    if (t === null) { o.err('(unclosed quote)'); return o; }
    if (!t.length) return o;
    var cmd = t[0], args = t.slice(1);
    var r = this.repoAt();
    var fsRepo = r || (this.local.inited ? this.local : null);
    var inRepo = !!r;
    function files() { return inRepo ? r.work : (w.loose = w.loose || {}); }
    switch (cmd) {
      case 'git': {
        var sub = args[0];
        if (!sub) { o.p('usage: git <command> [<args>]'); return o; }
        if (sub === '--version') { G.version(null, [], o); return o; }
        var rest = args.slice(1);
        if (sub === 'init') { G.init(r, rest, o, w); return o; }
        if (sub === 'clone') { G.clone(r, rest, o, w); return o; }
        if (sub === 'config') { G.config(r || this.local, rest, o, w); return o; }
        if (sub === 'help') { G.help(r, rest, o); return o; }
        if (!r) { o.err('fatal: not a git repository (or any of the parent directories): .git' + (this.local.inited && this.local.dir ? '\n(Your repository is in the folder ' + this.local.dir + ': try cd ' + this.local.dir + ')' : '')); return o; }
        if (!G[sub]) { o.err("git: '" + sub + "' is not a git command the playground knows. See 'help'."); return o; }
        try { G[sub](r, rest, o, w); } catch (e) { o.err('(playground error: ' + (e && e.message) + ')'); }
        return o;
      }
      case 'github': GH(this, args, o); return o;
      case 'echo': {
        var red = args.indexOf('>'), app = args.indexOf('>>');
        var k = red >= 0 ? red : app;
        var text = (k >= 0 ? args.slice(0, k) : args).filter(function (a) { return a !== '-e' && a !== '-n'; }).join(' ').replace(/\\n/g, '\n');
        if (k < 0) { o.p(text); return o; }
        var f = args[k + 1];
        if (!f) { o.err('bash: syntax error near unexpected token `newline\''); return o; }
        if (!inRepo && this.local.inited && this.cwd === '~' && this.local.dir) { /* writing outside the repo */ }
        var F = files();
        F[f] = (app >= 0 && F[f] !== undefined ? F[f] : '') + text + '\n';
        return o;
      }
      case 'printf': {
        var pr = args.indexOf('>'), pa = args.indexOf('>>'), pk = pr >= 0 ? pr : pa;
        var ptxt = (pk >= 0 ? args.slice(0, pk) : args).join(' ').replace(/\\n/g, '\n');
        if (pk < 0) { o.p(ptxt.replace(/\n$/, '')); return o; }
        var PF = files(); PF[args[pk + 1]] = (pa >= 0 && PF[args[pk + 1]] !== undefined ? PF[args[pk + 1]] : '') + ptxt;
        return o;
      }
      case 'sed': {
        // sed -i 's/old/new/[g]' file : the one form the playground knows
        var se = args.filter(function (a) { return a !== '-i'; });
        var sm = /^s(.)(.*?)\1(.*?)\1(g?)$/.exec(se[0] || '');
        if (args.indexOf('-i') < 0 || !sm) { o.err("sed: the playground only knows sed -i 's/old/new/' file"); return o; }
        var SF = files(), sf = se[1];
        if (SF[sf] === undefined) { o.err("sed: can't read " + sf + ': No such file or directory'); return o; }
        var sre = new RegExp(sm[2].replace(/[.+?^${}()|[\]\\]/g, '\\$&').replace(/\\\./g, '.'), sm[4] ? 'g' : '');
        SF[sf] = SF[sf].split('\n').map(function (l) { return l.replace(sre, sm[3]); }).join('\n');
        return o;
      }
      case 'cat': {
        var F2 = files();
        args.forEach(function (f) { if (F2[f] === undefined) o.err('cat: ' + f + ': No such file or directory'); else o.p(F2[f].replace(/\n$/, '')); });
        return o;
      }
      case 'touch': { var F3 = files(); args.forEach(function (f) { if (F3[f] === undefined) F3[f] = ''; }); return o; }
      case 'rm': { var F4 = files(); args.filter(function (a) { return a[0] !== '-'; }).forEach(function (f) { if (F4[f] === undefined) o.err("rm: cannot remove '" + f + "': No such file or directory"); else delete F4[f]; }); return o; }
      case 'mv': { var F5 = files(); if (F5[args[0]] === undefined) { o.err("mv: cannot stat '" + args[0] + "': No such file or directory"); return o; } F5[args[1]] = F5[args[0]]; delete F5[args[0]]; return o; }
      case 'ls': {
        if (this.cwd === '~') {
          var names = keys(w.loose || {});
          if (this.local.inited && this.local.dir) names.push(this.local.dir + '/');
          if (this.local.inited && !this.local.dir) names = names.concat(keys(this.local.work));
          o.p(names.sort().join('  ')); return o;
        }
        o.p(keys(files()).sort().join('  ')); return o;
      }
      case 'pwd': o.p(this.cwd.replace('~', '/home/you')); return o;
      case 'cd': {
        var d = args[0] || '~';
        if (d === '~' || d === '..' || d === '/home/you') { this.cwd = '~'; return o; }
        d = d.replace(/\/$/, '');
        if (this.cwd === '~' && (this.dirs[d])) { this.cwd = '~/' + d; return o; }
        o.err('bash: cd: ' + d + ': No such file or directory'); return o;
      }
      case 'mkdir': { args.filter(function (a) { return a[0] !== '-'; }).forEach(function (d) { w.dirs[d] = true; }); return o; }
      case 'clear': o.clear = true; return o;
      case 'help': o.p(HELP); return o;
      case 'hint': case 'solution': o.p('(Use the Hint and Show solution buttons under the challenge.)'); return o;
      default:
        o.err(cmd + ': command not found (the playground runs git, github and a few shell commands: ' + 'echo, cat, ls, rm, mv, touch, cd, mkdir, pwd, clear. Type help for the list.)');
        return o;
    }
  };

  var HELP = [
    'Shell: echo "text" > file   echo "more" >> file   cat file   ls   rm file   mv a b   touch file   cd dir   mkdir dir   clear',
    'Git:   init  clone  status  add  rm  mv  commit (-m, -a, --amend)  log (--oneline, --all, a..b)  show  diff (--staged)',
    '       branch  switch (-c)  checkout (-b)  restore (--staged)  merge  rebase (-i, --onto)  cherry-pick  revert',
    '       reset (--soft, --mixed, --hard)  stash  tag  reflog  clean  remote  fetch  pull (--rebase)  push (-u, --force-with-lease)',
    '       config  rev-parse  merge-base  cat-file',
    'GitHub (things that happen on github.com or on a teammate\'s computer):',
    '       github create name   github commit <branch> "message" file=text   github merge <branch> [--squash|--rebase]',
    '       github branch name   github delete-branch name   github fork',
    'Join commands with && to run several in one line.'
  ].join('\n');

  // ---------- read-only API for checks and drawings ----------
  World.prototype.api = function () {
    var w = this, r = w.local;
    var gh = function () { return w.ghRepo || null; };
    var A = {
      repo: r, world: w,
      head: function () { return r.head.ref || null; },
      detached: function () { return !r.head.ref && !!r.head.id; },
      id: function (rev) { return r.inited ? r.resolve(rev) : null; },
      has: function (b) { return r.branches[b] !== undefined; },
      branches: function () { return keys(r.branches).sort(); },
      msg: function (rev) { var id = A.id(rev); return id ? w.commits[id].msg : null; },
      parents: function (rev) { var id = A.id(rev); return id ? w.commits[id].parents.length : -1; },
      count: function (rev) { var id = A.id(rev); return id ? keys(r.ancestors(id)).length : 0; },
      only: function (a, b) { var x = A.id(a), y = A.id(b); return x && y ? countOnly(r, x, y) : -1; },
      ancestor: function (a, b) { var x = A.id(a), y = A.id(b); return !!(x && y && r.isAncestor(x, y)); },
      same: function (a, b) { var x = A.id(a), y = A.id(b); return !!x && x === y; },
      merges: function (rev) { var id = A.id(rev); if (!id) return 0; var n = 0, an = r.ancestors(id); for (var k in an) if (w.commits[k].parents.length > 1) n++; return n; },
      linear: function (rev) { return A.merges(rev) === 0; },
      msgs: function (rev) { var id = A.id(rev); if (!id) return []; return walk(r, [id], [], true).map(function (c) { return w.commits[c].msg.split('\n')[0]; }); },
      file: function (f, rev) { if (!rev) return r.work[f] === undefined ? null : r.work[f].replace(/\n$/, ''); var id = A.id(rev); if (!id) return null; var v = w.commits[id].tree[f]; return v === undefined ? null : v.replace(/\n$/, ''); },
      staged: function (f) { return r.index[f] === undefined ? null : r.index[f].replace(/\n$/, ''); },
      clean: function () { return r.inited && r.isClean() && !r.untracked().length; },
      cleanTracked: function () { return r.inited && r.isClean(); },
      untracked: function () { return r.untracked(); },
      conflicts: function () { return r.conflicts.slice(); },
      busy: function () { return r.state ? r.state.type : null; },
      tag: function (t) { return r.tags[t] ? r.tags[t].id : null; },
      tagMsg: function (t) { return r.tags[t] ? r.tags[t].msg : null; },
      stashes: function () { return r.stash.length; },
      upstream: function (b) { return r.upstream[b || r.head.ref] || null; },
      remote: function (n) { return r.remotes[n || 'origin'] || null; },
      rb: function (n) { return r.rb[n] || null; },
      inited: function () { return r.inited; },
      cwdInRepo: function () { return !!w.repoAt(); },
      config: function (k) { return r.config[cfgKey(k)]; },
      reflog: function () { return r.reflog.length; },
      // the repository on GitHub
      gh: function (b) { var R = gh(); return R && R.branches[b] ? R.branches[b] : null; },
      ghHas: function (b) { var R = gh(); return !!(R && R.branches[b] !== undefined); },
      ghCount: function (b) { var R = gh(); if (!R || !R.branches[b]) return 0; return keys(r.ancestors(R.branches[b])).length; },
      ghMsgs: function (b) { var R = gh(); if (!R || !R.branches[b]) return []; return walk(r, [R.branches[b]], [], true).map(function (c) { return w.commits[c].msg.split('\n')[0]; }); },
      ghFile: function (f, b) { var R = gh(); var id = R && R.branches[b || 'main']; if (!id) return null; var v = w.commits[id].tree[f]; return v === undefined ? null : v.replace(/\n$/, ''); },
      ghTag: function (t) { var R = gh(); return R && R.tags[t] ? R.tags[t].id : null; },
      ghBranches: function () { var R = gh(); return R ? keys(R.branches).sort() : []; },
      pushed: function (b) { var R = gh(); return !!(R && R.branches[b] && R.branches[b] === r.branches[b]); },
      ghMerges: function (b) { var R = gh(); if (!R || !R.branches[b]) return 0; var n = 0, an = r.ancestors(R.branches[b]); for (var k in an) if (w.commits[k].parents.length > 1) n++; return n; },
      ghAncestor: function (a, b) { var R = gh(); var x = A.id(a) || (R && R.branches[a]), y = R && R.branches[b]; return !!(x && y && r.isAncestor(x, y)); }
    };
    return A;
  };

  // A snapshot of everything the drawing needs.
  World.prototype.snapshot = function () {
    var w = this, r = w.local;
    function graphOf(repo, isRemote) {
      var tips = [];
      keys(repo.branches).forEach(function (b) { tips.push(repo.branches[b]); });
      if (!isRemote) {
        keys(repo.rb).forEach(function (b) { tips.push(repo.rb[b]); });
        if (repo.headId()) tips.push(repo.headId());
        if (repo.state && repo.state.type === 'rebase' && repo.state.origId) tips.push(repo.state.origId);
      }
      keys(repo.tags).forEach(function (t) { tips.push(repo.tags[t].id); });
      var reach = {};
      tips.forEach(function (t) { if (t) { var a = repo.ancestors(t); for (var k in a) reach[k] = true; } });
      var ghost = {};
      if (!isRemote) {
        // commits you can still get back through the reflog are drawn faded
        repo.reflog.slice(0, 30).forEach(function (e) { if (e.id && !reach[e.id]) { var a = repo.ancestors(e.id); for (var k in a) if (!reach[k]) ghost[k] = true; } });
        repo.stash.forEach(function (s) { if (s.base && !reach[s.base]) ghost[s.base] = true; });
      }
      var ids = keys(reach).concat(keys(ghost));
      var commits = ids.map(function (id) { var C = w.commits[id]; return { id: id, parents: C.parents.filter(function (p) { return reach[p] || ghost[p]; }), msg: C.msg.split('\n')[0], t: C.t, author: C.author, ghost: !!ghost[id] }; });
      commits.sort(function (a, b) { return a.t - b.t; });
      return {
        commits: commits,
        branches: keys(repo.branches).sort().map(function (b) { return { name: b, id: repo.branches[b], upstream: repo.upstream[b] || null }; }),
        remote: isRemote ? [] : keys(repo.rb).sort().map(function (b) { return { name: b, id: repo.rb[b] }; }),
        tags: keys(repo.tags).sort().map(function (t) { return { name: t, id: repo.tags[t].id }; }),
        head: isRemote ? null : (repo.head.ref ? { ref: repo.head.ref, id: repo.branches[repo.head.ref] || null } : { ref: null, id: repo.head.id }),
        defaultBranch: repo.head.ref || 'main'
      };
    }
    var local = r.inited ? graphOf(r, false) : null;
    var files = [];
    if (r.inited) {
      var ht = r.headTree();
      union(ht, r.index, r.work).forEach(function (f) {
        var s;
        if (r.conflicts.indexOf(f) >= 0) s = 'conflict';
        else if (r.index[f] === undefined && r.work[f] !== undefined && ht[f] === undefined) s = 'untracked';
        else {
          var st = ht[f] !== r.index[f], un = r.index[f] !== undefined && r.work[f] !== r.index[f];
          s = st && un ? 'staged+modified' : st ? (r.index[f] === undefined ? 'deleted (staged)' : ht[f] === undefined ? 'new (staged)' : 'staged') : un ? (r.work[f] === undefined ? 'deleted' : 'modified') : 'committed';
        }
        files.push({ name: f, status: s, text: r.work[f] === undefined ? null : r.work[f] });
      });
    }
    return {
      local: local,
      gh: w.ghRepo ? graphOf(w.ghRepo, true) : null,
      ghName: w.ghRepo ? w.ghRepo.name : null,
      files: files,
      state: r.state ? r.state.type : null,
      stash: r.stash.length,
      cwd: w.cwd,
      inited: r.inited,
      dir: r.dir,
      todoOpen: !!r.pendingTodo
    };
  };

  // build a world from a list of setup commands (run silently)
  function make(setup, opts) {
    var w = new World(opts);
    w.user = (opts && opts.setupUser) || 'You';
    (setup || []).forEach(function (line) {
      if (line.indexOf('todo: ') === 0) { var o0 = new Out(); w.local.saveTodo(line.slice(6).split(' | ').join('\n'), o0); return; }
      var o = w.run(line);
      if (!o.ok && !(opts && opts.tolerant)) throw new Error('setup command failed: ' + line + '\n' + o.lines.join('\n'));
    });
    w.user = (opts && opts.user) || 'You';
    return w;
  }

  var GitSim = { World: World, make: make, tokenize: tokenize, splitChain: splitChain, merge3lines: merge3lines, HELP: HELP };
  if (typeof module !== 'undefined' && module.exports) module.exports = GitSim;
  else root.GitSim = GitSim;
})(typeof window !== 'undefined' ? window : this);
