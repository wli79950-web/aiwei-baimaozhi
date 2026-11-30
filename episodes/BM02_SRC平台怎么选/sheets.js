// BM02 分镜总览板 + 竖屏手机模拟（画面铺满手机 + 平台界面示意，tools/lib/phonemock.js）
// 用法（仓库根目录，先跑 storyboard.js）：node episodes/BM02_SRC平台怎么选/sheets.js
// 产物：out/storyboard/overview_1.jpg …、phone_1.jpg …（不进 git）
const fs = require('fs'), path = require('path'), { pathToFileURL } = require('url');
const { chromium } = require('playwright');
const EP = __dirname, ROOT = path.resolve(EP, '../..'), OUT = path.join(EP, 'out', 'storyboard');
const E = JSON.parse(fs.readFileSync(path.join(EP, 'episode.json'), 'utf8'));
const phoneMock = require(path.join(ROOT, 'tools/lib/phonemock.js'));
const fmt = t => `${Math.floor(t / 60)}:${(t % 60).toFixed(1).padStart(4, '0')}`;
const items = E.shots.map(s => ({ img: path.join(OUT, s.id + '.png'), label: `${s.id} · ${s.layout} · ${fmt(s.t0)}`, s }));
(async () => {
  const b = await chromium.launch();
  const per = 8;
  for (let k = 0; k * per < items.length; k++) {
    const part = items.slice(k * per, (k + 1) * per);
    const html = `<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="${pathToFileURL(ROOT).href}/engine/tokens.css"><link rel="stylesheet" href="${pathToFileURL(ROOT).href}/engine/base.css">
<style>html,body{width:auto;height:auto;overflow:visible;background:#D9D3C7}body{padding:40px 48px;font-family:var(--f-cn);color:var(--char)}h1{font:400 40px/1 var(--f-disp);margin:0 0 24px}
.g{display:grid;grid-template-columns:repeat(4,405px);gap:28px 32px}figure{margin:0}img{width:405px;height:720px;display:block;border-radius:18px;box-shadow:0 18px 40px #0003}figcaption{margin-top:10px;font-size:20px;font-weight:700}</style></head>
<body><h1>BM02 竖屏分镜 · ${k + 1} / ${Math.ceil(items.length / per)}</h1><div class="g">${part.map(it => `<figure><img src="${pathToFileURL(it.img).href}"><figcaption>${it.label}</figcaption></figure>`).join('')}</div></body></html>`;
    const f = path.join(OUT, `_overview_${k + 1}.html`); fs.writeFileSync(f, html);
    const p = await b.newPage({ viewport: { width: 1860, height: 800 } }); await p.goto(pathToFileURL(f).href); await p.waitForTimeout(400);
    await p.screenshot({ path: path.join(OUT, `overview_${k + 1}.jpg`), type: 'jpeg', quality: 88, fullPage: true }); await p.close(); fs.unlinkSync(f);
    console.log(path.relative(ROOT, await phoneMock(b, part, path.join(OUT, `phone_${k + 1}.jpg`), { ROOT, perRow: 4, title: `BM02 竖屏 · 手机模拟 ${k + 1}` })));
  }
  await b.close();
})();
