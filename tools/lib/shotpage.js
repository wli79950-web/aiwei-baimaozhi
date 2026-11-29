// 生成一个镜头页面（engine/shot.js 挂载）：预览、渲染、AE 导出共用。页面以仓库根目录为 base。
// const html = shotPage(ROOT, spec, layout, { extra: '<style>…</style>', chapterZone: true, idtag: 'L-K01 · 票据档位' })
// 页面上：window.H = 镜头句柄；window.renderAt(t)；window.SETTLED = 全部入场完成的时间点；window.ERRS = 放不下 / 溢出
// 竖屏（1.10）：排版写了 "canvas": [1080, 1920] 就是竖屏镜头，页面加 <html class="fmt-portrait">（尺寸、字幕、背景板跟着换）。
// 渲染脚本用 shotPage.canvas(layout) 拿视口尺寸：const [w, h] = shotPage.canvas(layout)
const fs = require('fs'), path = require('path');
function brand(ROOT) { return JSON.parse(fs.readFileSync(path.join(ROOT, 'tokens/brand.json'), 'utf8')); }
function canvas(layout) { const c = layout && layout.canvas; return Array.isArray(c) && c.length === 2 ? c : [1920, 1080]; }
function isPortrait(layout) { const [w, h] = canvas(layout); return h > w; }
// 预览 / 检查页里画出平台界面区（竖屏）——正片和 AE 包里不放
function uiZones(ROOT) {
  const P = (brand(ROOT).layout.portrait || {}).platform_ui || [];
  return P.map(z => { const [x, y, w, h] = z.rect, vert = h > w;
    return `{ const e = document.createElement('div'); e.className = 'ui-zone${vert ? ' v' : ''}'; e.dataset.label = ${JSON.stringify((vert ? 'UI · ' : 'PLATFORM UI · ') + z.id.toUpperCase() + ' · 不放文字')}; e.style.cssText = 'left:${x}px;top:${y}px;width:${w}px;height:${h}px'; fr.appendChild(e); }`; }).join('\n');
}
module.exports = function shotPage(ROOT, spec, layout, o) {
  o = o || {};
  const V = isPortrait(layout);
  return `<!doctype html><html${V ? ' class="fmt-portrait"' : ''}><head><meta charset="utf-8"><base href="file://${ROOT}/">
<link rel="stylesheet" href="engine/tokens.css"><link rel="stylesheet" href="engine/base.css">
<link rel="stylesheet" href="engine/motion/motion.css"><link rel="stylesheet" href="cards/infocards/infocards.css"><link rel="stylesheet" href="engine/shot.css">
${spec.sc ? '<link rel="stylesheet" href="libs/screencast/screencast.css">' : ''}
<script src="engine/motion/tokens.js"></script><script src="engine/motion/motion.js"></script><script src="libs/icons/icons.js"></script>
<script src="cards/infocards/infocards.js"></script><script src="libs/backgrounds/backgrounds.js"></script>${spec.sc ? '<script src="libs/screencast/screencast.js"></script>' : ''}
<script src="engine/shot.js"></script>
<style>.idtag{position:absolute;right:64px;bottom:20px;font:500 18px/1 var(--f-mono);letter-spacing:.16em;color:var(--s-title);opacity:.38;z-index:70}</style>${o.extra || ''}
</head><body><section class="frame" id="fr"></section><script>
const fr = document.getElementById('fr');
window.H = SHOT.mount(fr, ${JSON.stringify(spec)}, ${JSON.stringify(layout)});
window.renderAt = t => SHOT.renderAt(H, t);
window.SETTLED = SHOT.settled(H);
${o.idtag ? `{ const e = document.createElement('div'); e.className = 'idtag'; e.textContent = ${JSON.stringify(o.idtag)}; fr.appendChild(e); }` : ''}
${o.chapterZone ? (V ? uiZones(ROOT) : `{ const e = document.createElement('div'); e.className = 'chapter-zone'; fr.appendChild(e); }`) : ''}
window.ERRS = H.errs;
window.ready = async () => { await Promise.all([document.fonts.ready, ...[...document.images].map(i => i.decode().catch(() => {}))]); window.ERRS = SHOT.check(H); };
</script></body></html>`;
};
module.exports.canvas = canvas;
module.exports.isPortrait = isPortrait;
