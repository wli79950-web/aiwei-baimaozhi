// BM03 分镜总览板 + 横屏手机竖拿模拟（横屏成片放进竖拿的手机里，看手机上字够不够大）
// 用法（仓库根目录，先跑 storyboard.js）：node episodes/BM03_三个挖洞平台/sheets.js
// 产物：out/storyboard/overview_1.jpg …、phone_1.jpg …（不进 git）
const fs = require('fs'), path = require('path'), { pathToFileURL } = require('url');
const { chromium } = require('playwright');
const EP = __dirname, ROOT = path.resolve(EP, '../..'), OUT = path.join(EP, 'out', 'storyboard');
const E = JSON.parse(fs.readFileSync(path.join(EP, 'episode.json'), 'utf8'));
const fmt = t => `${Math.floor(t / 60)}:${(t % 60).toFixed(1).padStart(4, '0')}`;
const items = E.shots.map(s => ({ img: pathToFileURL(path.join(OUT, s.id + '.png')).href, label: `${s.id} · ${s.layout} · ${fmt(s.t0)}–${fmt(s.t0 + s.dur)}` }));
const head = `<meta charset="utf-8"><link rel="stylesheet" href="${pathToFileURL(ROOT).href}/engine/tokens.css"><link rel="stylesheet" href="${pathToFileURL(ROOT).href}/engine/base.css">`;
async function snap(b, html, out, w) {
  const f = out.replace(/\.jpg$/, '.html'); fs.writeFileSync(f, html);
  const p = await b.newPage({ viewport: { width: w, height: 800 } }); await p.goto(pathToFileURL(f).href); await p.waitForTimeout(500);
  await p.screenshot({ path: out, type: 'jpeg', quality: 88, fullPage: true }); await p.close(); fs.unlinkSync(f); console.log(path.relative(ROOT, out));
}
(async () => {
  const b = await chromium.launch();
  const per = 9, pages = Math.ceil(items.length / per);
  for (let k = 0; k < pages; k++) {
    const part = items.slice(k * per, (k + 1) * per);
    await snap(b, `<!doctype html><html><head>${head}<style>html,body{width:auto;height:auto;overflow:visible;background:#D9D3C7}body{padding:40px 48px;font-family:var(--f-cn);color:var(--char)}h1{font:400 40px/1 var(--f-disp);margin:0 0 24px}
.g{display:grid;grid-template-columns:repeat(3,640px);gap:28px 32px}figure{margin:0}img{width:640px;height:360px;display:block;border-radius:14px;box-shadow:0 18px 40px #0003}figcaption{margin-top:10px;font-size:20px;font-weight:700}</style></head>
<body><h1>BM03 横屏分镜 · ${k + 1} / ${pages}</h1><div class="g">${part.map(it => `<figure><img src="${it.img}"><figcaption>${it.label}</figcaption></figure>`).join('')}</div></body></html>`, path.join(OUT, `overview_${k + 1}.jpg`), 2120);
  }
  // 手机竖拿看横屏：手机屏宽 390px（常见手机的逻辑宽度），画面按宽铺满，上下黑边
  const perP = 5, pp = Math.ceil(items.length / perP);
  for (let k = 0; k < pp; k++) {
    const part = items.slice(k * perP, (k + 1) * perP);
    await snap(b, `<!doctype html><html><head>${head}<style>html,body{width:auto;height:auto;overflow:visible;background:#D9D3C7}body{padding:40px 48px 70px;font-family:var(--f-cn);color:var(--char)}h1{font:400 40px/1 var(--f-disp);margin:0 0 6px}p{margin:0 0 30px;font-size:19px;opacity:.6}
.g{display:flex;gap:48px}.ph{width:390px;height:844px;border-radius:58px;background:#0b0b0c;padding:14px;box-shadow:0 30px 60px #0004}.sc{width:100%;height:100%;border-radius:46px;background:#000;display:flex;align-items:center;overflow:hidden}.sc img{width:100%}figure{margin:0}figcaption{margin-top:16px;text-align:center;font-size:20px;font-weight:700}</style></head>
<body><h1>BM03 · 手机竖拿看横屏 ${k + 1} / ${pp}</h1><p>屏宽 390pt 的手机竖着拿，画面按宽铺满（实际观看大小）</p><div class="g">${part.map(it => `<figure><div class="ph"><div class="sc"><img src="${it.img}"></div></div><figcaption>${it.label.split(' · ')[0]}</figcaption></figure>`).join('')}</div></body></html>`, path.join(OUT, `phone_${k + 1}.jpg`), 2300);
  }
  await b.close();
})();
