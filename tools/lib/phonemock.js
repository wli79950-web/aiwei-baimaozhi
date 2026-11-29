// 竖屏成片的手机模拟图（1.10）：把 1080×1920 的画面铺满竖拿的手机，盖上一层通用的平台界面示意
// （底部账号名 / 文案 / 进度条、右侧头像和按钮列，都用灰色占位块，不仿任何真实平台的图标和品牌），
// 用来检查「平台界面盖住的地方有没有放文字、字幕和主体会不会被挡」。
//   const phoneMock = require('./lib/phonemock.js');
//   await phoneMock(browser, [{ img: '/abs/S01.png', label: 'S01 · L-V01' }, …], '/abs/phone_v.jpg', { ROOT, perRow: 4 })
// 横屏成片的手机竖拿模拟仍用 tools/build_previews.js / 各期 storyboard 里的做法。
const fs = require('fs'), path = require('path'), { pathToFileURL } = require('url');

module.exports = async function phoneMock(browser, items, out, o) {
  o = o || {};
  const ROOT = o.ROOT || path.resolve(__dirname, '../..'), perRow = o.perRow || 4;
  const B = JSON.parse(fs.readFileSync(path.join(ROOT, 'tokens/brand.json'), 'utf8')), PT = B.layout.portrait || {};
  const [VW, VH] = [B.spec.orientations.portrait.w, B.spec.orientations.portrait.h], PW = 400, k = PW / VW, PH = Math.round(VH * k);
  const zone = id => ((PT.platform_ui || []).find(z => z.id === id) || { rect: [0, VH, 0, 0] }).rect.map(v => v * k);
  const [, by] = zone('bottom'), [rx, ry, rw] = zone('right');
  const ic = d => `<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="#fff" stroke-width="1.8" stroke-linejoin="round">${d}</svg>`;
  const ICONS = [
    '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
    '<path d="M4 5h16v11H9l-5 4z"/>',
    '<path d="M12 3l2.6 5.6 6 .7-4.4 4.1 1.2 6L12 16.5 6.6 19.4l1.2-6L3.4 9.3l6-.7z"/>',
    '<path d="M14 4l7 7-7 7v-4c-5 0-8 1.5-10 5 .5-6 3.5-10 10-11z"/>'];
  const phone = it => `<figure><div class="ph"><div class="sc" style="width:${PW}px;height:${PH}px">
    <img src="${pathToFileURL(it.img).href}">
    <div class="ui-b" style="top:${by}px"><i class="acct"></i><i class="l1"></i><i class="l2"></i><i class="bar"></i></div>
    <div class="ui-r" style="left:${rx + rw / 2 - 23}px;top:${ry}px"><i class="av"></i>${ICONS.map(d => `<div class="bt">${ic(d)}<i></i></div>`).join('')}</div>
  </div></div><figcaption>${it.label || ''}</figcaption></figure>`;
  const html = `<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="${pathToFileURL(ROOT).href}/engine/tokens.css"><link rel="stylesheet" href="${pathToFileURL(ROOT).href}/engine/base.css">
<style>html,body{width:auto;height:auto;overflow:visible;background:#D9D3C7}body{padding:48px 56px 40px;font-family:var(--f-cn);color:var(--char)}
h1{font:400 44px/1 var(--f-disp);margin:0 0 6px}p{margin:0 0 30px;font-size:19px;opacity:.6}
.g{display:grid;grid-template-columns:repeat(${perRow},${PW + 32}px);gap:36px 44px}
.ph{padding:16px;border-radius:58px;background:#0b0b0c;box-shadow:0 30px 60px #0004}.sc{position:relative;border-radius:44px;overflow:hidden;background:#000}.sc img{width:100%;height:100%;display:block}
.ui-b{position:absolute;left:0;right:0;bottom:0;padding:${10}px 18px 0;background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.55) 40%)}
.ui-b i{display:block;border-radius:6px;background:rgba(255,255,255,.82);height:11px;margin:9px 0}.ui-b .acct{width:38%;height:13px}.ui-b .l1{width:${Math.round(rx / PW * 100) - 8}%}.ui-b .l2{width:52%;opacity:.7}
.ui-b .bar{position:absolute;left:0;right:0;bottom:0;margin:0;height:3px;border-radius:0;background:rgba(255,255,255,.45)}
.ui-r{position:absolute;width:46px;display:flex;flex-direction:column;align-items:center;gap:16px}
.ui-r .av{width:42px;height:42px;border-radius:50%;background:rgba(255,255,255,.85);border:2px solid #fff;display:block}
.bt{display:flex;flex-direction:column;align-items:center;gap:5px;filter:drop-shadow(0 1px 2px #0008)}.bt i{display:block;width:26px;height:6px;border-radius:3px;background:rgba(255,255,255,.8)}
figcaption{margin-top:12px;text-align:center;font-size:20px;font-weight:700}</style></head>
<body><h1>${o.title || '竖屏 · 手机模拟'}</h1><p>${o.note || '画面铺满竖拿的手机；底部和右侧是通用的平台界面示意（灰色占位，不是任何真实平台），这里不应该有画面文字'}</p><div class="g">${items.map(phone).join('')}</div></body></html>`;
  const f = out.replace(/\.(jpg|png)$/i, '') + '_mock.html'; fs.writeFileSync(f, html);
  const p = await browser.newPage({ viewport: { width: 56 * 2 + perRow * (PW + 32) + (perRow - 1) * 44, height: 900 } });
  await p.goto(pathToFileURL(f).href); await p.evaluate(() => document.fonts.ready);
  await p.evaluate(() => Promise.all([...document.images].map(i => i.decode().catch(() => {})))); await p.waitForTimeout(150);
  await p.screenshot({ path: out, fullPage: true, type: 'jpeg', quality: 86 }); await p.close(); fs.unlinkSync(f);
  return out;
};
