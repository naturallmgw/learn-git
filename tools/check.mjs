// Checks the built site (run `npm run build` or /tmp/gitbuild.sh first, then: node tools/check.mjs [dist folder] [slug ...]).
// For every lesson: each playground starts, each challenge's goals are NOT all met at the start and ARE all met
// after its solution, solution commands succeed, quizzes are well formed, the standard sections exist,
// and internal links point at pages that exist.
import fs from 'fs'; import path from 'path'; import { createRequire } from 'module';
const require = createRequire(import.meta.url);
const here = path.dirname(new URL(import.meta.url).pathname);
fs.copyFileSync(path.join(here, '..', 'public', 'gitsim.js'), '/tmp/gitsim-check.cjs');
const S = require('/tmp/gitsim-check.cjs');
const dist = process.argv[2] && !process.argv[2].match(/^[a-z-]+$/) ? process.argv[2] : '/tmp/gitbuild/dist';
const only = process.argv.slice(2).filter((a) => /^[a-z0-9-]+$/.test(a));
const unesc = (s) => s.replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
const lessonsDir = path.join(dist, 'lessons');
const slugs = fs.readdirSync(lessonsDir).filter((s) => !only.length || only.includes(s));
const NEED = ['The picture', 'Try it', 'Challenges', 'Quiz', 'Exercises'];
let problems = 0, labs = 0, chals = 0;
const bad = (slug, msg) => { problems++; console.log(`✗ ${slug}: ${msg}`); };
const allPages = new Set();
(function walk(d) { for (const f of fs.readdirSync(d)) { const p = path.join(d, f); if (fs.statSync(p).isDirectory()) walk(p); else allPages.add('/learn-git/' + path.relative(dist, p).replace(/index\.html$/, '')); } })(dist);
for (const slug of slugs) {
  const html = fs.readFileSync(path.join(lessonsDir, slug, 'index.html'), 'utf8');
  const heads = [...html.matchAll(/<h2[^>]*>(.*?)<\/h2>/g)].map((m) => m[1].replace(/<[^>]+>/g, ''));
  for (const n of NEED) if (!heads.some((h) => h.startsWith(n))) bad(slug, `missing section "${n}"`);
  if (!heads.some((h) => h.startsWith('Build'))) bad(slug, 'missing a "Build" section');
  for (const m of html.matchAll(/class="lab" data-cfg="([^"]*)"(?: data-id="([^"]*)")?/g)) {
    labs++;
    const cfg = JSON.parse(unesc(m[1])); const id = m[2] || '(free)';
    let w;
    try { w = S.make(cfg.setup || [], { setupUser: cfg.setupUser }); } catch (e) { bad(slug, `lab ${id} setup failed: ${e.message.split('\n').slice(0, 3).join(' | ')}`); continue; }
    if (!cfg.goal) continue;
    chals++;
    if (!cfg.solution) bad(slug, `challenge ${id} has no solution`);
    if (!cfg.hint) bad(slug, `challenge ${id} has no hint`);
    const ev = (world) => cfg.goal.map((g) => { try { return !!new Function('g', 'return (' + g[1] + ');')(world.api()); } catch (e) { return 'ERR ' + e.message; } });
    const before = ev(w);
    if (before.some((x) => typeof x === 'string')) bad(slug, `challenge ${id}: a goal throws: ${before.find((x) => typeof x === 'string')}`);
    if (before.every((x) => x === true)) bad(slug, `challenge ${id}: goals are already met before the learner does anything`);
    for (const c of cfg.solution || []) {
      if (c.startsWith('todo: ')) { const o = { lines: [], ok: true, p(s) { this.lines.push(s); }, err(s) { this.ok = false; this.lines.push(s); } }; w.local.saveTodo(c.slice(6).split(' | ').join('\n'), o); if (!o.ok) bad(slug, `challenge ${id}: todo failed: ${o.lines.join(' ')}`); continue; }
      const okFail = /^#ok-fail /.test(c);
      const o = w.run(c.replace(/^#ok-fail /, ''));
      if (!o.ok && !okFail) bad(slug, `challenge ${id}: solution command failed: ${c}\n    ${o.lines.slice(0, 4).join('\n    ')}`);
    }
    const after = ev(w);
    after.forEach((x, i) => { if (x !== true) bad(slug, `challenge ${id}: goal not met after the solution: "${cfg.goal[i][0]}" (${cfg.goal[i][1]}) -> ${x}`); });
  }
  const qm = [...html.matchAll(/class="quiz" data-json="([^"]*)"/g)];
  if (!qm.length) bad(slug, 'no quiz');
  for (const q of qm) {
    const qs = JSON.parse(unesc(q[1]));
    if (qs.length < 5) bad(slug, `quiz has ${qs.length} questions (want 5 or more)`);
    qs.forEach((x, i) => { if (!x.q || !Array.isArray(x.o) || x.o.length < 3 || !(x.a >= 0 && x.a < x.o.length) || !x.w) bad(slug, `quiz question ${i + 1} is malformed`); });
    const pos = qs.map((x) => x.a); if (qs.length >= 5 && new Set(pos).size === 1) bad(slug, `every quiz answer is option ${pos[0] + 1}: vary the position of the right answer`);
  }
  const dets = (html.match(/<details/g) || []).length; if (dets < 3) bad(slug, `only ${dets} exercises (want 3 or more)`);
  if (!/<figure class="fig/.test(html)) bad(slug, 'no figure');
  for (const l of html.matchAll(/href="(\/learn-git\/[^"#?]*)/g)) if (!allPages.has(l[1]) && !allPages.has(l[1] + 'index.html')) bad(slug, `broken link ${l[1]}`);
}
console.log(`${slugs.length} lessons, ${labs} playgrounds, ${chals} challenges: ${problems ? problems + ' problem(s)' : 'all good'}`);
process.exit(problems ? 1 : 0);
