// 排版库位置：横屏 cards/layouts/（知识卡片板块 cards/），竖屏 cards_v/layouts/（竖屏知识卡片板块 cards_v/，1.10）。
// 信息卡库 cards/infocards/ 横竖共用；排版、配方、预览横竖分开。按 id 找排版一律走这里：
//   const LY = require('tools/lib/layouts.js');  LY.load(ROOT, 'L-V01')   LY.file(ROOT, 'L-K08')   LY.list(ROOT, 'portrait')
const fs = require('fs'), path = require('path');
const DIRS = { landscape: 'cards/layouts', portrait: 'cards_v/layouts' };
const RECIPES = { landscape: 'cards/recipes/recipes.json', portrait: 'cards_v/recipes/recipes.json' };
function file(ROOT, id) {
  for (const d of Object.values(DIRS)) { const f = path.join(ROOT, d, id + '.json'); if (fs.existsSync(f)) return f; }
  throw new Error(`找不到排版 ${id}（横屏在 ${DIRS.landscape}/，竖屏在 ${DIRS.portrait}/）`);
}
function load(ROOT, id) { return JSON.parse(fs.readFileSync(file(ROOT, id), 'utf8')); }
function list(ROOT, which) {
  return (which ? [DIRS[which]] : Object.values(DIRS)).flatMap(d => { const p = path.join(ROOT, d);
    return fs.existsSync(p) ? fs.readdirSync(p).filter(f => f.endsWith('.json') && !f.startsWith('_')).sort().map(f => path.join(p, f)) : []; });
}
function recipes(ROOT, which) { return JSON.parse(fs.readFileSync(path.join(ROOT, RECIPES[which || 'landscape']), 'utf8')).recipes; }
module.exports = { DIRS, RECIPES, file, load, list, recipes };
