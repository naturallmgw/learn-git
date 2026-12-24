// Branch Line playgrounds: a terminal, the commit graph drawn as a railway map, the files,
// and (for challenges) goals that tick themselves off. Needs gitsim.js first.
(function () {
  'use strict';
  if (!window.GitSim) return;
  var NS = 'http://www.w3.org/2000/svg';
  var PAL = ['#2e9b4f', '#e8772e', '#2b6cd4', '#c43f8a', '#7d4cc0', '#159a94', '#b88a12', '#d23f44', '#9a6233'];
  var $ = function (s, r) { return (r || document).querySelector(s); };
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text !== undefined) e.textContent = text; return e; }
  function svg(tag, attrs, parent) { var e = document.createElementNS(NS, tag); for (var k in attrs) e.setAttribute(k, attrs[k]); if (parent) parent.appendChild(e); return e; }
  var store = { get: function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } }, set: function (k, v) { try { localStorage.setItem(k, v); } catch (e) {} } };

  // ---------- drawing the graph as a railway map ----------
  function colourFor(name, order) {
    var i = order.indexOf(name);
    return PAL[(i < 0 ? order.length : i) % PAL.length];
  }
  function draw(box, g, opt) {
    box.innerHTML = '';
    if (!g || !g.commits.length) {
      var p = el('p', 'g-empty', opt.empty || 'No commits yet. Make one and the first station appears here.');
      box.appendChild(p); return;
    }
    var byId = {}; g.commits.forEach(function (c, i) { c.x = i; byId[c.id] = c; });
    // which name claims which line: the default branch first, then other branches by age
    var refs = [];
    var def = g.branches.filter(function (b) { return b.name === 'main' || b.name === 'master'; });
    var others = g.branches.filter(function (b) { return def.indexOf(b) < 0; });
    others.sort(function (a, b) { return (byId[a.id] ? byId[a.id].t : 0) - (byId[b.id] ? byId[b.id].t : 0); });
    def.concat(others).forEach(function (b) { refs.push({ name: b.name, id: b.id, kind: 'branch' }); });
    if (g.head && !g.head.ref && g.head.id) refs.push({ name: 'HEAD', id: g.head.id, kind: 'head' });
    g.remote.forEach(function (b) { refs.push({ name: b.name, id: b.id, kind: 'remote' }); });
    g.tags.forEach(function (t) { refs.push({ name: t.name, id: t.id, kind: 'tag' }); });
    // ghost tips: faded commits nothing else points to
    var isParent = {}; g.commits.forEach(function (c) { c.parents.forEach(function (p) { isParent[p] = 1; }); });
    g.commits.forEach(function (c) { if (c.ghost && !isParent[c.id]) refs.push({ name: '', id: c.id, kind: 'ghost' }); });
    var lanes = [], laneName = [], order = opt.order || [];
    refs.forEach(function (r) {
      var c = byId[r.id]; if (!c || c.lane !== undefined) return;
      var lane = lanes.length; lanes.push(r.name); laneName.push(r.kind === 'remote' ? r.name.split('/').slice(1).join('/') : r.name);
      while (c && c.lane === undefined) { c.lane = lane; c = byId[c.parents[0]]; }
    });
    g.commits.forEach(function (c) { if (c.lane === undefined) { c.lane = lanes.length; lanes.push(''); laneName.push(''); } });
    // squeeze lanes: a lane whose stations are all to the right of where another lane ends can share its row
    var rowOf = [], rowEnd = [];
    lanes.forEach(function (_, li) {
      var cs = g.commits.filter(function (c) { return c.lane === li; });
      var lo = Math.min.apply(null, cs.map(function (c) { var p = byId[c.parents[0]]; return p ? p.x : c.x; }));
      var hi = Math.max.apply(null, cs.map(function (c) { return c.x; }));
      var row = 0;
      if (li > 0) { row = 1; while (rowEnd[row] !== undefined && rowEnd[row] >= lo - 0) row++; }
      rowOf[li] = row; rowEnd[row] = Math.max(rowEnd[row] === undefined ? -1 : rowEnd[row], hi + 1);
    });
    var laneColour = laneName.map(function (n) { return n ? colourFor(n, order) : '#8a8f99'; });
    var DX = opt.dx || 58, DY = 46, X0 = 34, Y0 = 52;
    var rows = Math.max.apply(null, rowOf) + 1;
    var W = X0 * 2 + (g.commits.length - 1) * DX + 90, H = Y0 + (rows - 1) * DY + 50;
    var s = svg('svg', { viewBox: '0 0 ' + W + ' ' + H, width: W, height: H, class: 'g-svg', role: 'img', 'aria-label': opt.label || 'Commit graph' }, null);
    var gl = svg('g', {}, s), gs = svg('g', {}, s), gt = svg('g', {}, s);
    function pos(c) { return [X0 + c.x * DX, Y0 + rowOf[c.lane] * DY]; }
    // tracks
    g.commits.forEach(function (c) {
      var p1 = pos(c);
      c.parents.forEach(function (pid, k) {
        var p = byId[pid]; if (!p) return;
        var p0 = pos(p);
        var col = k === 0 ? laneColour[c.lane] : laneColour[p.lane];
        var d;
        if (p0[1] === p1[1]) d = 'M' + p0[0] + ' ' + p0[1] + ' H' + p1[0];
        else if (k === 0) { // branching off: run along the child's row, bend down near the parent
          var bx = Math.min(p1[0] - 10, p0[0] + Math.abs(p1[1] - p0[1]));
          d = 'M' + p0[0] + ' ' + p0[1] + ' L' + bx + ' ' + p1[1] + ' H' + p1[0];
        } else { // merging in: leave the parent's row, rise into the merge station
          var mx = Math.max(p0[0] + 10, p1[0] - Math.abs(p1[1] - p0[1]));
          d = 'M' + p0[0] + ' ' + p0[1] + ' H' + mx + ' L' + p1[0] + ' ' + p1[1];
        }
        svg('path', { d: d, class: 'g-track' + (c.ghost || p.ghost ? ' ghost' : ''), stroke: col }, gl);
      });
    });
    var headId = g.head ? g.head.id : null;
    // stations
    g.commits.forEach(function (c) {
      var p = pos(c), col = laneColour[c.lane];
      var grp = svg('g', { class: 'g-st' + (c.ghost ? ' ghost' : '') + (c.id === headId ? ' head' : '') }, gs);
      svg('title', {}, grp).textContent = c.id + ' ' + c.msg + (c.author && c.author !== 'You' ? ' (' + c.author + ')' : '') + (c.ghost ? ' (not on any branch: only the reflog remembers it)' : '');
      if (c.parents.length > 1) svg('rect', { x: p[0] - 9, y: p[1] - 9, width: 18, height: 18, rx: 9, class: 'g-int', stroke: col }, grp);
      else svg('circle', { cx: p[0], cy: p[1], r: 7.5, class: 'g-dot', stroke: col }, grp);
      if (c.id === headId) svg('circle', { cx: p[0], cy: p[1], r: 13, class: 'g-halo', stroke: col }, grp);
      var t = svg('text', { x: p[0], y: p[1] + 25, class: 'g-id' }, grp); t.textContent = c.id;
      var m = svg('text', { x: p[0], y: p[1] + 37, class: 'g-msg' }, grp); var mt = c.msg; m.textContent = mt.length > 11 ? mt.slice(0, 10) + '…' : mt;
    });
    // labels above stations
    var stack = {};
    function label(c, text, kind, col) {
      var p = pos(c), n = stack[c.id] || 0; stack[c.id] = n + 1;
      var y = p[1] - 17 - n * 17;
      var w = text.length * 6.6 + 12;
      var grp = svg('g', { class: 'g-lab ' + kind }, gt);
      svg('rect', { x: p[0] - w / 2, y: y - 12, width: w, height: 15, rx: kind === 'tag' ? 2 : 7.5, fill: kind === 'branch' || kind === 'headb' ? col : 'none', stroke: col }, grp);
      var tx = svg('text', { x: p[0], y: y - 1.5 }, grp); tx.textContent = text;
    }
    g.tags.forEach(function (t) { var c = byId[t.id]; if (c) label(c, '⚑ ' + t.name, 'tag', '#8a8f99'); });
    g.remote.forEach(function (b) { var c = byId[b.id]; if (c) label(c, b.name, 'remote', colourFor(b.name.split('/').slice(1).join('/'), order)); });
    g.branches.forEach(function (b) {
      var c = byId[b.id]; if (!c) return;
      var here = g.head && g.head.ref === b.name;
      label(c, (here ? 'HEAD → ' : '') + b.name, here ? 'headb' : 'branch', colourFor(b.name, order));
    });
    if (g.head && !g.head.ref && byId[g.head.id]) label(byId[g.head.id], 'HEAD (detached)', 'detached', '#d23f44');
    box.appendChild(s);
    // keep the newest stations in view
    box.scrollLeft = box.scrollWidth;
  }

  // ---------- one playground ----------
  function Lab(root) {
    var cfg; try { cfg = JSON.parse(root.dataset.cfg); } catch (e) { return; }
    this.cfg = cfg; this.root = root;
    var self = this;
    root.innerHTML = '';
    var head = el('div', 'lab-h');
    var ttl = el('p', 'lab-t'); ttl.appendChild(el('span', 'lab-k', cfg.goal ? 'Challenge' : 'Playground')); ttl.appendChild(document.createTextNode(cfg.title || 'Try it'));
    head.appendChild(ttl);
    var btns = el('div', 'lab-b');
    var reset = el('button', 'lb', 'Reset'); reset.type = 'button';
    btns.appendChild(reset);
    var hintB, solB;
    if (cfg.hint) { hintB = el('button', 'lb', 'Hint'); hintB.type = 'button'; btns.appendChild(hintB); }
    if (cfg.solution) { solB = el('button', 'lb', 'Show solution'); solB.type = 'button'; btns.appendChild(solB); }
    head.appendChild(btns);
    root.appendChild(head);
    if (cfg.ask) { var ask = el('p', 'lab-ask'); ask.innerHTML = cfg.ask; root.appendChild(ask); }
    if (cfg.goal) {
      this.goalList = el('ul', 'lab-goals');
      cfg.goal.forEach(function (gq) { var li = el('li', '', gq[0]); self.goalList.appendChild(li); });
      root.appendChild(this.goalList);
    }
    this.note = el('div', 'lab-note'); this.note.hidden = true; root.appendChild(this.note);
    var body = el('div', 'lab-body');
    var term = el('div', 'lab-term');
    this.out = el('div', 'lab-out'); this.out.setAttribute('role', 'log'); this.out.setAttribute('aria-live', 'polite');
    var form = el('form', 'lab-in');
    this.prompt = el('span', 'lab-pr');
    this.input = el('input'); this.input.type = 'text'; this.input.autocomplete = 'off'; this.input.spellcheck = false; this.input.setAttribute('autocapitalize', 'off');
    this.input.setAttribute('aria-label', 'Type a command');
    this.input.placeholder = cfg.placeholder || 'type a command, e.g. git status';
    form.appendChild(this.prompt); form.appendChild(this.input);
    term.appendChild(this.out); term.appendChild(form);
    var side = el('div', 'lab-side');
    var gcap = el('p', 'lab-cap', 'Your repository');
    this.gbox = el('div', 'lab-graph');
    this.ghcap = el('p', 'lab-cap gh'); this.ghcap.hidden = true;
    this.ghbox = el('div', 'lab-graph gh'); this.ghbox.hidden = true;
    var fcap = el('p', 'lab-cap', 'Files');
    this.files = el('ul', 'lab-files');
    this.view = el('pre', 'lab-view'); this.view.hidden = true;
    side.appendChild(gcap); side.appendChild(this.gbox); side.appendChild(this.ghcap); side.appendChild(this.ghbox); side.appendChild(fcap); side.appendChild(this.files); side.appendChild(this.view);
    body.appendChild(term); body.appendChild(side);
    root.appendChild(body);
    // rebase todo editor
    this.ed = el('div', 'lab-ed'); this.ed.hidden = true;
    this.ed.appendChild(el('p', 'lab-edt', 'Rebase todo list: one line per commit, oldest first. Change pick to reword (and edit the message after the id), squash, fixup, edit or drop; move lines to reorder.'));
    this.edText = el('textarea'); this.edText.rows = 6; this.edText.spellcheck = false; this.ed.appendChild(this.edText);
    var eb = el('div', 'lab-edb'); var save = el('button', 'lb pri', 'Save and start the rebase'); save.type = 'button'; var cancel = el('button', 'lb', 'Cancel'); cancel.type = 'button';
    eb.appendChild(save); eb.appendChild(cancel); this.ed.appendChild(eb);
    term.appendChild(this.ed);
    this.hist = []; this.hi = 0; this.order = [];
    form.addEventListener('submit', function (e) { e.preventDefault(); self.exec(self.input.value); });
    this.input.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowUp') { if (self.hi > 0) { self.hi--; self.input.value = self.hist[self.hi]; } e.preventDefault(); }
      else if (e.key === 'ArrowDown') { if (self.hi < self.hist.length) { self.hi++; self.input.value = self.hist[self.hi] || ''; } e.preventDefault(); }
    });
    term.addEventListener('click', function (e) { if (e.target === term || e.target === self.out) self.input.focus(); });
    reset.addEventListener('click', function () { self.start(); self.input.focus(); });
    if (hintB) hintB.addEventListener('click', function () { self.say(cfg.hint, 'hint'); });
    if (solB) solB.addEventListener('click', function () {
      var sol = cfg.solution.map(function (c) { return c.replace(/^#ok-fail /, ''); });
      self.say('One way to do it (type the commands yourself, or press Run them):\n' + sol.join('\n'), 'sol', function () {
        self.start(); sol.forEach(function (c) { if (c.indexOf('todo: ') === 0) self.saveTodo(c.slice(6).split(' | ').join('\n')); else self.exec(c, true); });
      });
    });
    save.addEventListener('click', function () { self.saveTodo(self.edText.value); });
    cancel.addEventListener('click', function () { self.ed.hidden = true; self.w.local.pendingTodo = null; self.print('(rebase cancelled: nothing changed)', 'dim'); self.input.disabled = false; self.input.focus(); });
    this.start();
  }
  Lab.prototype.say = function (text, kind, act) {
    this.note.hidden = false; this.note.className = 'lab-note ' + kind; this.note.innerHTML = '';
    var p = el('pre', '', text); this.note.appendChild(p);
    if (act) { var b = el('button', 'lb', 'Run them'); b.type = 'button'; b.addEventListener('click', act); this.note.appendChild(b); }
    var x = el('button', 'lb x', 'Close'); x.type = 'button'; var self = this; x.addEventListener('click', function () { self.note.hidden = true; }); this.note.appendChild(x);
  };
  Lab.prototype.start = function () {
    var cfg = this.cfg;
    try { this.w = GitSim.make(cfg.setup || [], { setupUser: cfg.setupUser || 'You' }); }
    catch (e) { this.out.textContent = 'This playground could not start: ' + e.message; return; }
    this.order = [];
    this.out.innerHTML = '';
    this.ed.hidden = true; this.input.disabled = false;
    this.solved = false; this.root.classList.remove('solved');
    if (cfg.intro) this.print(cfg.intro, 'dim');
    else this.print(cfg.goal ? 'Type commands below. The goals above tick themselves off as you reach them. Type help for the commands this playground knows.' : 'Type commands below and watch the graph change. Type help for the commands this playground knows.', 'dim');
    this.refresh();
  };
  Lab.prototype.print = function (text, cls) {
    var p = el('div', 'll' + (cls ? ' ' + cls : ''), text);
    this.out.appendChild(p); this.out.scrollTop = this.out.scrollHeight;
  };
  Lab.prototype.exec = function (line, quiet) {
    line = (line || '').trim(); this.input.value = '';
    if (!line) return;
    this.hist.push(line); this.hi = this.hist.length;
    this.print(this.promptText() + line, 'cmd');
    if (line === 'clear') { this.out.innerHTML = ''; this.refresh(); return; }
    var o = this.w.run(line);
    var self = this;
    o.lines.forEach(function (l) {
      var cls = /^(fatal|error|CONFLICT)|^.+: command not found|^Automatic merge failed/.test(l) ? 'err' : /^hint:|^\(/.test(l) ? 'dim' : '';
      self.print(l, cls);
    });
    if (o.editor) { this.ed.hidden = false; this.edText.value = o.editor.text; this.input.disabled = true; this.edText.focus(); }
    this.refresh();
  };
  Lab.prototype.saveTodo = function (text) {
    var o = { lines: [], ok: true, p: function (s) { this.lines.push.apply(this.lines, String(s).split('\n')); }, err: function (s) { this.ok = false; this.p(s); } };
    this.w.local.saveTodo(text, o);
    var self = this;
    o.lines.forEach(function (l) { self.print(l, /^(error|fatal|CONFLICT)/.test(l) ? 'err' : ''); });
    if (o.editor) { this.edText.value = o.editor.text; return; }
    this.ed.hidden = true; this.input.disabled = false; this.input.focus();
    this.refresh();
  };
  Lab.prototype.promptText = function () {
    var w = this.w, r = w.local, at = w.repoAt();
    var b = at ? (r.state ? (r.head.ref || r.headId() || '') + '|' + r.state.type.toUpperCase().replace('CHERRY-PICK', 'CHERRY-PICKING').replace('REBASE', 'REBASE').replace('MERGE', 'MERGING') : (r.head.ref || (r.head.id ? r.head.id + '...' : ''))) : '';
    return w.cwd + (b ? ' (' + b + ')' : '') + ' $ ';
  };
  Lab.prototype.refresh = function () {
    var w = this.w, snap = w.snapshot(), self = this;
    this.prompt.textContent = this.promptText();
    // keep colours stable for each branch name during a session
    function remember(name) { if (name && self.order.indexOf(name) < 0) self.order.push(name); }
    ['main', 'master'].forEach(function (n) { if (snap.local && snap.local.branches.some(function (b) { return b.name === n; })) remember(n); });
    if (snap.gh) snap.gh.branches.forEach(function (b) { remember(b.name); });
    if (snap.local) { snap.local.branches.forEach(function (b) { remember(b.name); }); snap.local.remote.forEach(function (b) { remember(b.name.split('/').slice(1).join('/')); }); }
    draw(this.gbox, snap.local, { order: this.order, label: 'Your repository as a railway map', empty: snap.inited ? (snap.cwd === '~' && snap.dir ? 'The repository is in the folder ' + snap.dir + '. cd into it.' : 'No commits yet. Make one and the first station appears here.') : 'No repository here yet. Start one with git init, or git clone.' });
    if (snap.gh) {
      this.ghcap.hidden = false; this.ghbox.hidden = false;
      this.ghcap.textContent = 'On GitHub: ' + snap.ghName;
      draw(this.ghbox, snap.gh, { order: this.order, label: 'The repository on GitHub', empty: 'Empty repository on GitHub. Push to it to see stations here.' });
    } else { this.ghcap.hidden = true; this.ghbox.hidden = true; }
    this.files.innerHTML = '';
    if (!snap.files.length) this.files.appendChild(el('li', 'none', snap.inited ? 'No files yet' : 'No repository yet'));
    snap.files.forEach(function (f) {
      var li = el('li', 'f-' + f.status.replace(/[^a-z]+/g, '-'));
      var b = el('button', '', f.name); b.type = 'button';
      b.addEventListener('click', function () { self.view.hidden = false; self.view.textContent = f.text === null ? '(deleted in the working tree)' : f.name + '\n' + '─'.repeat(Math.min(28, f.name.length + 6)) + '\n' + (f.text || '(empty file)'); });
      li.appendChild(b); li.appendChild(el('span', 'fs', f.status));
      self.files.appendChild(li);
    });
    if (snap.stash) this.files.appendChild(el('li', 'stashrow', 'Stash: ' + snap.stash + (snap.stash === 1 ? ' entry' : ' entries')));
    if (this.cfg.goal) this.check();
  };
  Lab.prototype.check = function () {
    var api = this.w.api(), lis = this.goalList.children, all = true;
    this.cfg.goal.forEach(function (g, i) {
      var ok = false;
      try { ok = !!(new Function('g', 'return (' + g[1] + ');'))(api); } catch (e) { ok = false; }
      lis[i].classList.toggle('ok', ok); if (!ok) all = false;
    });
    if (all && !this.solved) {
      this.solved = true; this.root.classList.add('solved');
      this.print('All goals reached. Challenge solved!', 'win');
      var id = this.root.dataset.id;
      if (id) { var k = 'git-labs', d; try { d = JSON.parse(store.get(k) || '[]'); } catch (e) { d = []; } if (d.indexOf(id) < 0) { d.push(id); store.set(k, JSON.stringify(d)); } }
    }
    if (!all && this.solved) { this.solved = false; this.root.classList.remove('solved'); }
  };

  function boot() {
    Array.prototype.forEach.call(document.querySelectorAll('.lab[data-cfg]'), function (r) { if (!r._lab) r._lab = new Lab(r); });
  }
  window.BranchLineLab = { boot: boot, draw: draw };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})();
