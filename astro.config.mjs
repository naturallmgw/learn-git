import { defineConfig } from 'astro/config';
import mdx from '@astrojs/mdx';

// Terminal sessions (```console) are drawn like a departure board: commands, comments,
// errors and diff lines get their own classes. Blocks marked `run` were produced by
// tools/run-sessions.py with real Git, and say so.
const text = (n) => (n.type === 'text' ? n.value : (n.children || []).map(text).join(''));
const terminal = {
  name: 'branch-line-terminal',
  pre(node) {
    if (this.options.lang !== 'console') return;
    this.addClassToHast(node, 'term');
    if (/\brun\b/.test(this.options.meta?.__raw || '')) node.properties['data-real'] = 'Real Git output';
  },
  line(node) {
    if (this.options.lang !== 'console') return;
    const t = text(node);
    let cls = null;
    if (/^\$ #( |$)/.test(t)) {
      cls = 'lm';
      node.children = [{ type: 'text', value: t.slice(2) }];
    } else if (t.startsWith('$ ')) {
      cls = 'lc';
      node.children = [
        { type: 'element', tagName: 'span', properties: { class: 'pr' }, children: [{ type: 'text', value: '$ ' }] },
        { type: 'element', tagName: 'span', properties: {}, children: [{ type: 'text', value: t.slice(2) }] },
      ];
    } else if (/^# /.test(t) || t === '#') cls = 'lm';
    else if (/^(fatal|error|CONFLICT|Automatic merge failed| ! \[rejected\]|bash: )/.test(t)) cls = 'le';
    else if (/^(diff --git|index [0-9a-f]|@@ |--- |\+\+\+ )/.test(t)) cls = 'lh';
    else if (/^\+/.test(t)) cls = 'la';
    else if (/^-/.test(t)) cls = 'ld';
    if (cls) this.addClassToHast(node, cls);
  },
};

// GitHub Pages serves the site at https://<user>.github.io/<repository>/
// If the repository gets another name, change base to match it.
export default defineConfig({
  site: 'https://naturallmgw.github.io',
  base: '/learn-git',
  trailingSlash: 'always',
  integrations: [mdx()],
  markdown: {
    shikiConfig: {
      themes: { light: 'github-light', dark: 'github-dark-dimmed' },
      defaultColor: false,
      transformers: [terminal],
    },
  },
});
