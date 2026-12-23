// Branch Line: small scripts for every page. No libraries.
// theme, progress (localStorage 'git-done'), network map and progress bars, search,
// copy buttons, quizzes and click-to-load YouTube videos.
(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var store = {
    get: function (k, d) { try { var v = localStorage.getItem(k); return v === null ? d : v; } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  };

  // theme: timetable (light) or night board (dark)
  var tg = $('#theme');
  function setLabel() {
    var dark = document.documentElement.dataset.theme === 'dark';
    if (tg) tg.setAttribute('aria-label', dark ? 'Switch to the light timetable' : 'Switch to the night board');
  }
  setLabel();
  if (tg) tg.addEventListener('click', function () {
    var t = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
    document.documentElement.dataset.theme = t;
    store.set('git-theme', t);
    var m = $('meta[name=theme-color]'); if (m) m.content = t === 'dark' ? '#0c1118' : '#f5f1e6';
    setLabel();
  });

  // progress: stations visited
  function done() { try { return JSON.parse(store.get('git-done', '[]')) || []; } catch (e) { return []; } }
  function saveDone(a) { store.set('git-done', JSON.stringify(a)); }
  function paint() {
    var d = done();
    var tot = $('#tot');
    if (tot) tot.textContent = d.length + ' / ' + tot.dataset.total + ' visited';
    $$('.mod').forEach(function (el) { el.classList.toggle('done', d.indexOf(el.id.slice(2)) >= 0); });
    $$('.map .mn').forEach(function (el) { el.classList.toggle('done', d.indexOf(el.dataset.m) >= 0); });
    $$('.world').forEach(function (w) {
      var mods = $$('.mod', w), n = mods.filter(function (m) { return m.classList.contains('done'); }).length;
      var bar = $('.prog .bar i', w), cnt = $('.prog .cnt', w);
      if (bar) bar.style.width = (mods.length ? 100 * n / mods.length : 0) + '%';
      if (cnt) cnt.textContent = n + ' of ' + mods.length + ' visited';
    });
    $$('.done[data-m]').forEach(function (b) {
      var on = d.indexOf(b.dataset.m) >= 0;
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
      b.textContent = on ? 'Station visited ✓' : 'Mark station visited';
    });
  }
  $$('.done[data-m]').forEach(function (b) {
    b.addEventListener('click', function () {
      var d = done(), i = d.indexOf(b.dataset.m);
      if (i >= 0) d.splice(i, 1); else d.push(b.dataset.m);
      saveDone(d); paint();
    });
  });
  paint();
  // repaint when progress changes in another tab or arrives from the learner's account
  window.addEventListener('storage', function (e) { if (e.key === 'git-done') paint(); });

  // search: every word typed must appear in a station's title, topics, intro or headings
  var find = $('#find'), out = $('#findResults'), fc = $('#findCount');
  if (find && out) {
    var mods = $$('.mod[data-find]');
    var run = function () {
      var words = find.value.toLowerCase().split(/\s+/).filter(Boolean);
      out.innerHTML = '';
      if (!words.length) { out.hidden = true; fc.textContent = ''; return; }
      var hits = mods.filter(function (m) {
        var h = m.dataset.find;
        return words.every(function (w) { return h.indexOf(w) >= 0; });
      });
      var inTitle = function (m) { var t = m.dataset.title.toLowerCase(); return words.every(function (w) { return t.indexOf(w) >= 0; }) ? 0 : 1; };
      hits.sort(function (a, b) { return inTitle(a) - inTitle(b); });
      hits.slice(0, 12).forEach(function (m) {
        var li = document.createElement('li'), a = document.createElement('a');
        a.href = m.dataset.href;
        a.textContent = m.dataset.title;
        var p = $('.topics', m);
        if (p) { var s = document.createElement('span'); s.textContent = p.textContent; a.appendChild(s); }
        li.appendChild(a); out.appendChild(li);
      });
      out.hidden = hits.length === 0;
      fc.textContent = hits.length === 0 ? 'No stations match' : hits.length === 1 ? '1 station' : (hits.length > 12 ? 'Showing 12 of ' : '') + hits.length + ' stations';
    };
    find.addEventListener('input', run);
    find.addEventListener('keydown', function (e) {
      if (e.key === 'Enter') { var a = $('a', out); if (a) { e.preventDefault(); location.href = a.href; } }
      if (e.key === 'Escape') { find.value = ''; run(); }
    });
  }

  // copy buttons: terminal blocks copy only the commands
  $$('pre.astro-code').forEach(function (pre) {
    var b = document.createElement('button');
    b.type = 'button'; b.className = 'cpy';
    var term = pre.classList.contains('term');
    b.textContent = term ? 'Copy commands' : 'Copy';
    b.addEventListener('click', function () {
      var text;
      if (term) {
        var lines = [], cont = false, inDoc = null;
        $$('.line', pre).forEach(function (l) {
          var t = l.textContent;
          if (inDoc !== null) { lines.push(t); if (t === inDoc) inDoc = null; return; }
          if (l.classList.contains('lc')) {
            var c = t.replace(/^\$ /, ''); lines.push(c);
            var m = /<<-?\s*'?"?(\w+)'?"?\s*$/.exec(c); if (m) inDoc = m[1];
            cont = /\\$/.test(c); return;
          }
          if (cont) { lines.push(t); cont = /\\$/.test(t); }
        });
        text = lines.join('\n');
      } else text = pre.querySelector('code') ? pre.querySelector('code').innerText : pre.innerText;
      var ok = function () { b.textContent = 'Copied'; setTimeout(function () { b.textContent = term ? 'Copy commands' : 'Copy'; }, 1400); };
      if (navigator.clipboard) navigator.clipboard.writeText(text).then(ok, function () { b.textContent = 'Select and copy'; });
      else b.textContent = 'Select and copy';
    });
    pre.appendChild(b);
  });

  // quizzes: <div class="quiz" data-json='[{"q":..,"o":[..],"a":1,"w":".."}]'>
  $$('.quiz').forEach(function (el) {
    var qs; try { qs = JSON.parse(el.dataset.json || '[]'); } catch (e) { return; }
    var right = 0, answered = 0;
    var score = document.createElement('p'); score.className = 'qscore';
    function upd() { score.textContent = answered < qs.length ? answered + ' of ' + qs.length + ' answered' : 'Score: ' + right + ' of ' + qs.length; }
    qs.forEach(function (q, qi) {
      var box = document.createElement('div'); box.className = 'qq';
      var p = document.createElement('p'); p.textContent = (qi + 1) + '. ' + q.q; box.appendChild(p);
      var opts = document.createElement('div'); opts.className = 'qo'; box.appendChild(opts);
      var why = document.createElement('p'); why.className = 'qw'; why.hidden = true;
      q.o.forEach(function (o, oi) {
        var b = document.createElement('button'); b.type = 'button'; b.textContent = o;
        b.addEventListener('click', function () {
          $$('button', opts).forEach(function (x, xi) { x.disabled = true; if (xi === q.a) x.classList.add('right'); });
          if (oi !== q.a) b.classList.add('wrong'); else right++;
          answered++;
          why.textContent = (oi === q.a ? 'Right. ' : 'Not quite. ') + q.w; why.hidden = false; upd();
        });
        opts.appendChild(b);
      });
      box.appendChild(why); el.appendChild(box);
    });
    upd(); el.appendChild(score);
  });

  // YouTube: load the player only when asked
  $$('.video[data-yt]').forEach(function (v) {
    var btn = $('.yt-face', v); if (!btn) return;
    btn.addEventListener('click', function () {
      var f = document.createElement('iframe');
      f.src = 'https://www.youtube.com/embed/' + encodeURIComponent(v.dataset.yt) + '?autoplay=1&rel=0';
      f.referrerPolicy = 'strict-origin-when-cross-origin';
      f.title = btn.getAttribute('aria-label').replace(/^Play the video: /, '');
      f.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture';
      f.allowFullscreen = true;
      btn.replaceWith(f);
    });
  });
})();
