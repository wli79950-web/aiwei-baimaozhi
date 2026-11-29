// 渲染脚本共用：页面打开后，按页面的画布尺寸（engine/tokens.css 的 --W / --H）调整视口。
// 横屏页面 1920×1080；竖屏页面 <html class="fmt-portrait"> 是 1080×1920（视觉系统 1.10）。
//   const { fitViewport } = require('./canvas.js');  await p.goto(...); const [W, H] = await fitViewport(p);
async function canvasOf(page) {
  return page.evaluate(() => {
    const cs = getComputedStyle(document.documentElement), w = parseFloat(cs.getPropertyValue('--W')), h = parseFloat(cs.getPropertyValue('--H'));
    return w > 0 && h > 0 ? [w, h] : [1920, 1080];
  });
}
async function fitViewport(page) {
  const [w, h] = await canvasOf(page), v = page.viewportSize();
  if (!v || v.width !== w || v.height !== h) await page.setViewportSize({ width: w, height: h });
  return [w, h];
}
module.exports = { canvasOf, fitViewport };
