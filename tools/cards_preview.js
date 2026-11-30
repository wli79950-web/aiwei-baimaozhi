// 知识卡片预览：配方表（横屏 cards/recipes/recipes.json；竖屏 cards_v/recipes/recipes.json）里每条配方的示例镜头，用镜头运行时（engine/shot.js）挂出来，取「全部入场完成」那一帧
// 用法：node tools/cards_preview.js [配方 id …]     → docs/previews/cards/<配方 id>.jpg、sheet_1….jpg、report.txt（横屏配方）
//       node tools/cards_preview.js --portrait [配方 id …]  → 竖屏配方（cards_v/）：docs/previews/cards_v/<配方 id>.jpg、sheet_1….jpg、report.txt、phone.jpg（手机模拟）
// 检查：信息卡放得下 / 字号 / 颜色（tools/lib/pagecheck.js）· 文字标签不溢出 · 每屏装饰小字 ≤ 16 · 图解 / 标注 / 倾斜卡不出画面、不进章节进度条区（竖屏：文字不进平台界面区）
// 示例内容是示意，图片是风格样张（不进正片）。
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..'), PORTRAIT = process.argv.includes('--portrait'), TMP = path.join(ROOT, 'out/cards_preview');
const OUT = path.join(ROOT, PORTRAIT ? 'docs/previews/cards_v' : 'docs/previews/cards');   // 横竖预览分开放
const pageCheck = require('./lib/pagecheck.js'), shotPage = require('./lib/shotpage.js');
const BRAND = JSON.parse(fs.readFileSync(path.join(ROOT, 'tokens/brand.json'), 'utf8'));
const LYS = require('./lib/layouts.js'), RECIPES = LYS.recipes(ROOT, PORTRAIT ? 'portrait' : 'landscape');
const LAYOUT = id => LYS.load(ROOT, id);
const DECOR_MAX = BRAND.type.decor.per_frame_max, PT = BRAND.layout.portrait || {};
const isV = r => shotPage.isPortrait(LAYOUT(r.layout));
fs.mkdirSync(OUT, { recursive: true }); fs.mkdirSync(TMP, { recursive: true });
const only = process.argv.slice(2).filter(a => !a.startsWith('--'));

(async () => {
  const b = await chromium.launch(process.env.PLAYWRIGHT_EXECUTABLE_PATH ? { executablePath: process.env.PLAYWRIGHT_EXECUTABLE_PATH, args: ['--disable-gpu'] } : {}), report = [];
  const ARGS = [Object.fromEntries(Object.entries(BRAND.color).map(([k, v]) => [k, v.hex])), BRAND.contrast.forbidden, BRAND.type.meaningful_min, BRAND.type.decor_min, BRAND.contrast.text_min, BRAND.type.decor.per_card_max];
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  const list = RECIPES.filter(r => !only.length || only.includes(r.id));
  const bad = list.filter(r => isV(r) !== PORTRAIT); if (bad.length) throw new Error('配方方向和配方表不一致：' + bad.map(r => r.id).join('、'));
  const { fitViewport } = require('../engine/canvas.js'), clean = [];
  for (const r of list) {
    // 竖屏配方（1.10）：视口 1080×1920，没有章节进度条区，图解 / 标注的文字不能进平台界面区
    const V = isV(r), bar = V ? (PT.chapter_bar || { h: 0 }).h : BRAND.layout.chapter_bar.h, ui = V ? (PT.platform_ui || []).map(z => z.rect) : [];
    const f = path.join(TMP, r.id + '.html');
    fs.writeFileSync(f, shotPage(ROOT, { id: r.id, ...r.example }, LAYOUT(r.layout), { chapterZone: true, idtag: r.id + ' · ' + r.name }));
    const errs = []; p.removeAllListeners('pageerror'); p.on('pageerror', e => errs.push('页面错误 ' + e.message));
    await p.goto('file://' + f); const [CW, CH] = await fitViewport(p); await p.evaluate(() => window.ready()); await p.waitForTimeout(120);
    await p.evaluate(() => window.renderAt(window.SETTLED));
    const chk = await p.evaluate(`(${pageCheck})(${ARGS.map(a => JSON.stringify(a)).join(',')})`);
    errs.push(...chk.errs, ...(await p.evaluate(() => window.ERRS)));
    errs.push(...await p.evaluate(([max, bar, W, H, ui]) => {
      const e = [], fr = document.getElementById('fr'), nd = fr.querySelectorAll('[data-role="decor"]').length;
      if (nd > max) e.push('装饰小字 ' + nd + ' 处，每屏最多 ' + max + ' 处');
      fr.querySelectorAll('.ic-at,.ic-node,.ic-sw,.ic-zone,.ic-tile,.ic-callout,.ic-pillbox').forEach(x => { const r = x.getBoundingClientRect(); if (r.left < -2 || r.right > W + 2 || r.top < bar - 2 || r.bottom > H + 2) e.push((x.closest('.ic') || x).dataset.label + ' 的「' + x.textContent.slice(0, 8) + '」出画面或压到章节进度条区'); });
      // 竖屏：带字的元素（信息卡、标签、装饰小字、字幕以外的文字）不能进平台界面区
      const hit = (r, z) => Math.min(r.right, z[0] + z[2]) - Math.max(r.left, z[0]) > 2 && Math.min(r.bottom, z[1] + z[3]) - Math.max(r.top, z[1]) > 2;
      // 按文字本身的范围查（Range），不按卡片外框：窗口、卡片的外框可以进，字不行
      if (ui.length) { const tw = document.createTreeWalker(fr, NodeFilter.SHOW_TEXT), seen = new Set(); let n;
        while ((n = tw.nextNode())) { const t = n.textContent.trim(), host = n.parentElement; if (!t || host.closest('.sub,.idtag,.ui-zone')) continue;
          const cs = getComputedStyle(host); if (cs.visibility === 'hidden' || cs.display === 'none') continue;
          const rg = document.createRange(); rg.selectNodeContents(n); const z = [...rg.getClientRects()].map(r => ui.find(z => hit(r, z))).find(Boolean);
          const who = (host.closest('[data-label]') || host).dataset.label || host.className.split(' ')[0];
          if (z && !seen.has(who + t)) { seen.add(who + t); e.push(who + ' 的「' + t.slice(0, 8) + '」进了平台界面区（竖屏这里会被平台的标题 / 按钮盖住）'); } } }
      return e;
    }, [DECOR_MAX, bar, CW, CH, ui]));
    const todo = await p.evaluate(() => [...document.querySelectorAll('.todo')].map(t => t.textContent.replace('待补组件', '')));
    report.push(`${r.id}：${errs.length ? '✗ ' + errs.join('；') : '✓'}${todo.length ? '　｜ 待补：' + todo.join(' / ') : ''}`);
    const outImg = path.join(OUT, r.id + '.jpg');
    const buf = await p.screenshot({ type: 'jpeg', quality: 82 });
    for (let t = 0; t < 4; t++) { try { if (fs.existsSync(outImg)) fs.unlinkSync(outImg); fs.writeFileSync(outImg, buf); break; } catch (e) { if (t === 3) throw e; await p.waitForTimeout(150); } }
    // 竖屏：另存一张去掉预览标注（平台界面区斜线、编号）的干净画面，给手机模拟图用
    if (V) { await p.evaluate(() => document.querySelectorAll('.ui-zone,.idtag').forEach(e => { e.style.display = 'none'; })); await p.screenshot({ path: path.join(TMP, r.id + '_clean.png') }); clean.push({ img: path.join(TMP, r.id + '_clean.png'), label: r.id + ' · ' + r.name.replace(/^竖屏 · /, '') }); }
  }
  // 总览板：横屏每张 10 个（2 列 × 5 行）→ sheet_N.jpg；竖屏每张 10 个（5 列 × 2 行）→ sheet_vN.jpg
  if (!only.length) {
    const SET = RECIPES, per = 10, pages = Math.ceil(SET.length / per), tag = '';
    fs.readdirSync(OUT).filter(n => new RegExp('^sheet_' + tag + '\\d+\\.jpg$').test(n)).forEach(n => fs.unlinkSync(path.join(OUT, n)));
    for (let g = 0; g < pages; g++) {
      const cells = SET.slice(g * per, g * per + per).map(r => `<div class="c"><img src="file://${OUT}/${r.id}.jpg"><b>${r.id} · ${r.name}</b><i>${r.function || ''}</i></div>`).join('');
      const html = `<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="file://${ROOT}/engine/tokens.css"><link rel="stylesheet" href="file://${ROOT}/engine/base.css">
<style>html,body{width:2000px;height:auto;overflow:visible;background:#E9E3D6}body{padding:40px;font-family:var(--f-cn);color:var(--char)}
h1{font:400 56px/1 var(--f-disp);margin:0 0 8px}p{margin:0 0 28px;font-size:22px;opacity:.6}
.g{display:grid;grid-template-columns:${PORTRAIT ? 'repeat(5,1fr)' : '1fr 1fr'};gap:34px ${PORTRAIT ? 28 : 40}px}.c img{width:100%;display:block;border-radius:14px}.c b{display:block;font-size:26px;margin-top:10px}.c i{display:block;font-style:normal;font-size:20px;opacity:.6;margin-top:4px}</style></head>
<body><h1>知识卡片 · ${PORTRAIT ? '竖屏' : ''}配方预览 ${g + 1} / ${pages}</h1><p>配方表 ${PORTRAIT ? 'cards_v' : 'cards'}/recipes/recipes.json 的示例镜头 · 内容为示意，图片为风格样张（不进正片）</p><div class="g">${cells}</div></body></html>`;
      const hf = path.join(TMP, `sheet_${tag}${g + 1}.html`); fs.writeFileSync(hf, html);
      const sp = await b.newPage({ viewport: { width: 2000, height: 800 } }); await sp.goto('file://' + hf); await sp.waitForTimeout(300);
      await sp.screenshot({ path: path.join(OUT, `sheet_${tag}${g + 1}.jpg`), fullPage: true, type: 'jpeg', quality: 80 }); await sp.close();
    }
    fs.writeFileSync(path.join(OUT, 'report.txt'), report.join('\n') + '\n');
    if (PORTRAIT && clean.length) console.log(path.relative(ROOT, await require('./lib/phonemock.js')(b, clean, path.join(OUT, 'phone.jpg'), { ROOT, perRow: 4, title: '竖屏配方 · 手机模拟' })));
  }
  await b.close();
  console.log(report.join('\n'));
  if (report.some(l => l.includes('✗'))) process.exit(1);
})();
