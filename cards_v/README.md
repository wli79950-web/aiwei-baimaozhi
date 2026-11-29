# 竖屏知识卡片板块（`cards_v/`，1.10 起）

竖屏 1080×1920 的知识卡片和横屏（`cards/`）**分开放**，只有信息卡库共用：

| 部分 | 位置 | 说明 |
|---|---|---|
| 排版 | `cards_v/layouts/`（`L-V01`…） | 竖屏专属构图 + 槽位，`"canvas": [1080, 1920]`；线框 `layouts/previews/`，总览 `docs/previews/cards_v/layouts_sheet.jpg` |
| 配方 | `cards_v/recipes/recipes.json`（+ `recipes.md`） | 竖屏叙事功能 → 竖屏排版 + 信息卡 + 图片 + 动效；预览 `docs/previews/cards_v/`（`sheet_*.jpg`、手机模拟 `phone.jpg`） |
| 信息卡 | **共用** `cards/infocards/` | 同一套组件、样式、字号、动效；竖屏页面里尺寸档 XL 自动是 952×576。竖屏沉淀出来的新信息卡也放进这个共用库，横屏一样能用 |
| 图片 | 每期现生成，放本期目录 | 风格提示词 `cards/images/styles.json` 是视觉系统的一部分；竖屏构图要的图（竖长贴纸、手持手机）在生图清单里写明比例 |

- 规则：`STYLE.md` 4.1（不留章节进度条区、字幕底边 y = 1500 / 56px、平台界面区不放文字）。
- 检查：`python3 tools/layout_lint.py`（竖屏排版放进 `cards/layouts/` 会报错，反过来也一样）· `node tools/layout_preview.js --portrait` · `node tools/cards_preview.js --portrait`。
- 按 id 找排版统一用 `tools/lib/layouts.js`（横竖两个库都找）。
