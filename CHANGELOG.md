# 更新记录

## 1.21.0 · 2026-11-29 · 视觉系统 1.13：竖屏知识卡片和横屏一样多
- 用户要求竖屏素材沉淀到和横屏一样。横屏每个排版都有了竖屏版：新增 44 个**竖屏孪生排版**（`cards_v/layouts/L-VK01`…`L-VN25`，另有 `L-VK08` / `L-VK10` 两个全槽位版本），槽位 id、类型、字号、配色和横屏一样，只重新排了竖屏位置（右侧按钮列那段高度里带字的元素右沿到 x = 952）；横屏 `L-K07` / `L-K13` / `L-K29` / `L-N02` / `L-N03` / `L-N10` 由竖屏原创 `L-V01`–`L-V08` 承担。竖屏排版共 **58 个**（横屏 50 个）。
- 竖屏配方 `cards_v/recipes/recipes.json` 1.2.0：每个孪生排版一条（内容取自横屏配方，横屏坐标的引线 / 装饰字 / 道具不搬）+ 8 条叙事配方 `RV-…`（横屏 `R-…` 的竖屏版），共 **66 条**（横屏 58 条）。放不下的文案按竖屏改了断行 / 缩短（如 L-VK22 终端卡只留关键三行、L-VN14 改用档位条）。66 条全部通过预览检查（放得下、字号、配色、文字不进平台界面区），竖屏总览 `docs/previews/cards_v/sheet_1–7.jpg`、手机模拟 `phone.jpg`、线框总览 `layouts_sheet.jpg` 重出。
- 排版检查 108 个（横 50 + 竖 58）全部通过，`test_layouts.py` 269 项通过。AE 抽查 5 个结构特殊的孪生（之字形徽章、圆盘中心、放大镜、噪音堆、AI 复核表）：模拟 AE 测试通过，还原对比平均差 ≤ 1.19 色阶。
- 修 AI 复核卡（`review`）的叉号：原来用的「✗」不在任何随包字体里（网页落到系统字体，AE 导出会拒绝），改成 MiSans 自带的「✕」；横竖两边的 `R-AI-REVIEW` 预览和信息卡样例重出。
- 文档：`cards_v/README.md`（58 个竖屏排版全表）、`STYLE.md` 4.2、`README.md`、`用户要求汇总.md`（7t）。`brand.json` 1.13.0。

## 1.20.0 · 2026-11-29 · 视觉系统 1.12：字体发光（「中」档，横竖屏都用）
- 用户看过 不发光 / 弱 / 中 / 强 四档对比后选「中」、横竖屏都用。`brand.json` 1.12.0 新增 `type.glow`（两层光晕：12px · 42%、38px · 26%，颜色跟字色）；`gen_tokens.py` 生成 `--glow-ts`；`engine/base.css` 只给炭黑场的大字（标题、动态大字、关键词、大数字、文字标签大字、重点色字）加 `text-shadow`，色块 / 朱橙卡 / 卡片白卡上的字、正文、字幕、奶油白场不发光。配色检查 17/17 通过。
- AE：`page_aex.js` 标出发光的文字；`ae_lib.jsx` 在原文字层下面建两层「·发光」文字 + 高斯模糊（`ADBE Gaussian Blur 2`），父子挂在原层下，源文本 / 不透明度用表达式跟原层；还原对比也画出光晕。模拟 AE 测试补了高斯模糊效果和 `text.sourceText` 表达式。横屏演示包（6 镜头，表达式 17 条）、竖屏演示包（11 镜头，表达式 180 条）全部通过，还原对比平均差 ≤ 0.76 色阶。**没有在真 AE 里运行过；AE 模糊度和网页光晕半径是近似对应。**
- 预览按发光重出：横屏配方 58 张 + 总览、竖屏配方 14 张 + 总览 + 手机模拟、信息卡样例页和演示帧、演示关键帧 F1–F4。只有渲染噪声的没换。
- 文档：`CLAUDE.md`、`STYLE.md` 3（字体发光）、`docs/rules/AE包规范.md`、`用户要求汇总.md`（7s）。

## 1.19.0 · 2026-11-29 · 视觉系统 1.11：竖屏知识卡片独立成 `cards_v/`；动态字体 + 营销模型
用户要求：竖屏的知识卡片和横屏分开，只有信息卡复用；竖屏沉淀自己专属的排版和信息卡（信息卡横竖通用），参考 TikTok 博主 Brandon Marketing 的手法（动态字体、营销模型、图形变换、关键词强调）。
- **竖屏知识卡片独立成 `cards_v/`**：竖屏排版 `cards_v/layouts/`、竖屏配方 `cards_v/recipes/`（`recipes.json` 1.1.0 + `recipes.md`）、预览 `docs/previews/cards_v/`（配方 `sheet_*.jpg`、手机模拟 `phone.jpg`、线框总览 `layouts_sheet.jpg`）。横屏 `cards/` 只放横屏（配方表回到 58 条，1.2.1）。信息卡库 `cards/infocards/` 共用。
- 新增 `tools/lib/layouts.js`（按 id 在两个排版库里找排版），`export_shots.js`、`cards_preview.js`、`infocard_check.js`、BM01 模板脚本都改用它；`layout_lint.py` 默认查两个库，竖屏排版放进 `cards/layouts/`（或反过来）会报错；`layout_preview.js` 线框图按库输出，`--portrait` / `--landscape` 只出一边；`recipes_md.py` 横竖各出一份；`test_layouts.py` 181 项通过。
- **新动效预设**（`tokens/motion.json` 1.1.0）：`pop`（缩放 0.6→1，settle 回弹，线性淡入）、`growUp`（缩放 Y 0→1，锚点底边）、`slide`（从 dx / dy 偏移处滑到位）。网页 `engine/motion/motion.js` 和 AE `ae/motion_ae.jsx` 同一条曲线，`test_motion.js` 新增 8 项逐帧比对（共 112 项通过）；`ae_lib.jsx` 锚点 / 透明度跟随、`build_ae.py` 同步。
- **新信息卡（共用库，横竖都能用）**：`kinetic` 动态大字（逐词卡口播弹出；`**词**` 放大、`{{词}}` 放大 + 重点色、`[[词]]` 色块、`~~词~~` 划掉）、`formula` 公式、`funnel` 漏斗、`matrix` 四象限（点从一格 slide 到焦点格）、`cycle` 飞轮、`bars` 柱状对比（growUp + countUp）。`samples.json` 加 7 个样例，`infocard_check.js` A / B 场 64 个样例全部通过，信息卡预览重出。
- **竖屏专属排版 + 配方** `L-V09`–`L-V14`：动态大字、公式竖排、漏斗、四象限、飞轮、柱状对比；14 条竖屏配方全部通过（文字不进平台界面区）。
- **AE**：竖屏演示期 `ae/examples/demo_v/` 加到 11 个镜头（S06–S11 用新信息卡和新预设：pop 32 处、growUp 2 处、slide 1 处），模拟 AE 测试全部通过，还原对比平均差 ≤ 0.31 色阶。**没有在真 AE 里运行过。**
- 文档：`CLAUDE.md`、`STYLE.md`（4.1 改为指向 `cards_v/`，新增 4.2 竖屏专属表达，8 动效）、`cards_v/README.md`（新）、`cards/layouts/README.md`（竖屏表移到 `cards_v/`）、`cards/infocards/README.md`、`engine/motion/README.md`、`cards/recipes/README.md`、`docs/rules/`、`ae/`、`README.md`、`SETUP.md`。`brand.json` 1.11.0。

## 1.18.2 · 2026-11-29 · 排版总览横竖分开；信息卡横竖共用
- 排版线框总览分成两张：`docs/previews/layouts/sheet.jpg` 只放横屏 50 个（恢复成 1.10 之前那张），竖屏 8 个单独出 `sheet_v.jpg`（`layout_preview.js` 按方向分组出板）。
- 信息卡库横竖屏共用同一套组件、样式、字号和动效。唯一跟画布有关的是 `size: 'XL'`：`IC.render` 改为按页面的 `--sz-*` 变量取尺寸档（新增 `IC.sizeOf`），竖屏页面里 XL 是 952×576，横屏仍是 1104×576。`infocard_check.js` 全部通过，横屏预览无变化；竖屏配方 8/8 通过。

## 1.18.1 · 2026-11-29 · 预览图补上视觉系统 1.9 的质感
- 信息卡预览（`docs/previews/infocards/`：A / B 场样例页、演示帧 D1–D10 和入场途中帧、手机模拟 phone_1 / 2，共 70 张）和录屏 B 场预览（`docs/previews/screencast/S3`、`S3_mid`）按 1.9 重出：卡片顶光微渐变 + 顶边高光 + 双层阴影，B 场「图纸工作台」背景（暖白顶光 + 暗角 + 极淡点阵 + 十字基准标）。这些图以前停在 1.9 之前的样子。`infocard_check.js`、`screencast_check.js` 全部通过。
- 背景板预览 `sheet_backgrounds.jpg`：BG2 说明改成「奶油白 · 图纸工作台（1.9 升级）」。
- 只有渲染噪声（平均差 ≤ 1 色阶）的预览没有替换（配色板、演示帧 F1–F4、横屏手机模拟、配方预览、录屏 S1 / S2）；陶瓷贴纸样张板 1.4 起停用，保持原样。

## 1.18.0 · 2026-11-29 · 视觉系统 1.10：横屏、竖屏都能出
用户要仓库既能做横屏也能做竖屏（2026-11-29 确认：竖屏单独成期；竖屏不留章节进度条区；字幕放在画面约 3/4 高处；竖屏字幕 56px，其余字号沿用横屏）。
- **规格**（`tokens/brand.json` 1.10.0）：`spec.orientations` 加 `portrait` 1080×1920；`layout.portrait`：章节进度条区 0、内容从 y = 56 起、字幕底边 y = 1500（距底 420）字号 56、平台界面区（底部 380px + 右侧按钮列 x ≥ 952 / y 880–1540，不放文字）、XL 尺寸档 952×576；`background.portrait`：雷达中心 (540, 1040)、竖屏十字标位置。`gen_tokens.py` 生成 `--W` / `--H` 和 `html.fmt-portrait` 一组覆盖变量。`contrast_check.py` 17/17 通过（配色没变）。
- **页面和渲染**：`base.css` / `motion.css` 的画布尺寸改用 `--W` / `--H`；`engine/shot.js`、`libs/screencast/screencast.js`、`cards/infocards/infocards.js` 的 SVG 尺寸按页面画布取；`tools/lib/shotpage.js` 按排版 `canvas` 给竖屏页面加 `fmt-portrait`，预览页画出平台界面区（`.ui-zone`）；新增 `engine/canvas.js`（`fitViewport`），`render.js` / `render_mb.js` / `render_alpha.js` / `shots_v2.js` 打开页面后按画布开视口。
- **背景板库**：`make_backgrounds.js` 同时生成横屏和竖屏（`_v`）底板 + 动态层，焦点组件横竖共用；`BGLIB.mount` 在竖屏页面自动用 `_v` 版。横屏文件没有变化。
- **排版库**：新增竖屏排版 `L-V01`–`L-V08`（封面钩子、英雄物件 + 标签、步骤纵列、上下对比、录屏 + 讲解卡、大数字、手机屏幕、反转大字）。`layout_lint.py` 支持竖屏规则（平台界面区不放文字、字幕区、利用率按平台界面区以上算、竖屏 XL），横屏 50 个排版的检查结果逐项不变；`test_layouts.py` 新增竖屏夹具 `L-T02` 和 11 项竖屏检查（连同 58 个正式排版共 110 项通过）；`layout_preview.js` 画竖屏线框。
- **配方表** 1.3.0：新增 8 条竖屏配方（`"orientation": "portrait"`）。`cards_preview.js --portrait` 出竖屏预览 `sheet_v1.jpg`、`report_v.txt` 和手机模拟 `phone_v.jpg`（新增 `tools/lib/phonemock.js`：画面铺满手机 + 通用平台界面示意，灰色占位，不仿真实平台），并按文字本身的范围检查有没有文字进平台界面区。8/8 通过。
- **AE 包**：`episode.json` 的 `orientation` 决定合成尺寸（竖屏 1080×1920）；排版方向和本期不一致时 `export_shots.js` 一开始就停；`build_ae.py` 竖屏查平台界面区文字、整帧图层按本期尺寸查；`ae_lib.jsx` 合成尺寸读 `SPEC.w / h`；`mock_ae_test.js` 按本期尺寸查主合成和章节进度条区 / 平台界面区。新增竖屏演示期 `ae/examples/demo_v/`（5 个镜头，含录屏）：模拟测试全部通过，还原对比平均差异 ≤ 0.31 色阶。横屏演示期重新打包，结果和以前一致。**都没有在真 AE 里运行过。**
- BM01 的 `storyboard.js` / `render_mp4.js`（新一期的模板）视口按排版 `canvas` 取。
- 文档：`CLAUDE.md`、`STYLE.md`（新增 4.1 竖屏）、`docs/rules/制作流程.md`、`AE包规范.md`、`素材与视觉系统.md`、`用户要求汇总.md`（7q）、`cards/layouts/README.md`、`cards/recipes/README.md`、`libs/backgrounds/README.md`、`ae/README.md`、`README.md`、`SETUP.md`。

## 1.17.0 · 2026-11-28 · 知识卡片库 1.2.0（58 条配方）与 BM01 实战沉淀
- **新增 2 条配方**（`cards/recipes/recipes.json` v1.2.0、`recipes.md`、`docs/previews/cards/sheet_1–6.jpg`）：
  - `R-STEP3`（三步大卡片流转 · 配贴纸）：大号 `step` 步骤卡强制内嵌透明实物贴纸（`img`），杜绝大卡片只放小图标显得空洞；
  - `R-DECL`（权威声明横幅 + 引用卡）：无原文截图时上半屏补克莱因蓝声明横幅（`tone: "aux"`），消除上半屏大片留白。
- **升级 3 条已有配方**：`L-N15`（章节页增克莱因蓝步骤胶囊 + 朱橙关键词 + `bar: true` 橙短线）、`L-K13`（反转大字配朱橙分割线，保留干净奶油白大字）、`L-N12B`（左右 6 格对称 + 蓝橙撞色焦点）。
- **工具链与校验**：`cards_preview.js` 全部 58/58 零错误重出并覆盖 `sheet_1–6.jpg` 与 `report.txt`；`ae/build_ae.py`、`ae/export_shots.js`、`tools/cards_preview.js` 兼容 Windows UTF-8 与 `PLAYWRIGHT_EXECUTABLE_PATH`；`engine/shot.js` 支持 `ambBase`。

## 1.16.0 · 2026-11-28 · 视觉系统 1.9：大号信息卡内嵌图片、B 场图纸质感与微材质升级
- **大号信息卡内嵌图片**（`cards/infocards/infocards.js`）：除原有 `keyword` / `step` / `tier` 外，扩展 `define`、`quote`、`list`、`stat`、`verdict`、`chip`、`jd`、`skill`、`risk` 全部原生支持 `img` 贴纸内嵌与文字区自动让位（自带 `drop` 入场动效）；圆形 `stat` / `verdict` 改为居中列排保护，消除圆形裁切与孤字；`verdict` 新增 `markTone: "aux"` 支持克莱因蓝冷静确认记号。
- **B 奶油白场「图纸工作台」升级**（`tools/make_backgrounds.js`）：`BG2_cream_plate.png` 改为暖白顶光径向渐变 + 边缘柔和暗角；`BG2_radar_lines.svg` 叠加与 `BG3` 呼应的 48px 炭黑极淡点阵与 5 处十字基准标，拉平 A/B 两场质感落差且保持 AE 分层结构不变。
- **卡片与窗口微材质升级**（`cards/infocards/infocards.css`、`engine/base.css`、`engine/shot.css`）：保持纯色板 `background-color`（通过色板校验），叠加顶光微渐变、1.5px 顶边微高光切边与双层接触/氛围阴影；技能树未解锁卡 `.t-ghost` 改为蓝图点阵 + 虚线框；窗口顶栏微光与截图区内阴影压边；SC02 模切贴纸双层柔和落影；`shot.js` / `shot.css` 支持克莱因蓝辅助引导线（`aux`）与色块下方副标间距自适应（`.lab:has(.blk) small`）。
- **56 条完整配方精修与重渲染**（`cards/recipes/recipes.json` v1.1、`recipes.md`、`docs/previews/cards/`）：为 16 个大号信息卡配方内嵌实物贴纸；激活克莱因蓝冷静对照（`L-K22`、`L-N19`、`L-N20`、`L-N23`、`L-N24`、`R-AI-REVIEW`、`R-JD`）；修复 `L-N01` 编号遮挡、`L-N12B` 孤字与双朱橙、`L-N19`/`L-N20` 色块压副标、`L-N22` 标签微压、`L-N25` 圆内文字裁切、`R-SKILL` 顶距拥挤等细节；补强 `L-K07`/`L-K13`/`L-K14`/`L-N07`/`L-N16` 构造层。
- **全量校验通过**：`contrast_check.py`（17/17）、`layout_lint.py`（50/50）、`infocard_check.js`（A/B 场 57 样例 + 10 演示帧确定性）、`cards_preview.js`（56/56 零错误）。`brand.json` 升至 1.9.0，`STYLE.md`、`cards/infocards/README.md` 同步更新。

## 1.15.0 · 2026-11-28 · P6：镜头运行时、配方表、AE 包生成器
- **镜头运行时** `engine/shot.js`（全局 `SHOT`）：一个镜头 = 排版 + 填充（信息卡 / 图片 / 文字）+ 背景板 + 丰富度元素 + 入场时间；网页预览、MP4、AE 包都从同一份镜头描述出。`tools/lib/shotpage.js` 生成镜头页面。
- **入场时间表**：`IC.plan`（卡片里每个部件什么时候、用哪个动效入场）和 `SHOT.plan`（每个画面元素）。网页 `IC.animate` / `SHOT.renderAt` 和 AE 导出读同一份；重构后 56 张预览逐像素不变。
- **配方表** `cards/recipes/recipes.json`（56 条：50 个排版 + AI 对话 / AI 审查 / 技能栈 / 招聘要求 / 工具对比 / 面试金句 6 种新叙事功能），`recipes.md` 由 `tools/recipes_md.py` 生成；`tools/cards_preview.js` 改为从配方表出预览。
- **AE 包生成器** `python3 ae/build_ae.py <期目录>`：字体覆盖表 → 导出（`ae/export_shots.js` + `ae/lib/page_aex.js`：每个画面元素拆成透明 PNG + AE 文字层，逐段设字体，入场关键帧用 BMAE）→ 分层 / 章节进度条区 / 缺字形硬检查 → 拼脚本（`ae/ae_lib.jsx`，ES3）→ 收素材和字体 → 模拟 AE 测试 → zip。
  - 多部件卡片、图解、倾斜卡放进「部件预合成」；部件 = PNG 主层 + 挂在下面的文字层（透明度表达式跟随）；`maskUp` 用轨道遮罩，`countUp` 用滑块 + 表达式。
  - 录屏：窗口边框 PNG + 录屏预合成（原片 + 时间重映射 + 推镜关键帧 + 打码实色块 / 标注框挂在原片层下 + 聚光反转蒙版 + 标签），和网页 `SC.keyframes` 同一套数学。光标、引线不重建，模糊打码做成实色块（写进包里 README）。
  - **还原对比**：只用导出的图层在浏览器里拼回 settled 那一帧，和网页原画面逐像素比（演示期 6 个镜头平均差异 ≤ 0.7 色阶），三联图随包附带。
  - 模拟测试 `ae/mock_ae_test.js` 由挖洞号的自有工具改造：去掉 IP 区 / HUD / 字幕层检查；新增父层有关键帧时挂子层报错、拆维后写整体位置报错、开启时间重映射自带首尾关键帧、图层重名、章节进度条区文字检查；探测报告没覆盖的修剪路径、滑块控制按官方文档补。**没有在真 AE 里运行过。**
  - 演示期 `ae/examples/demo/`（5 个配方镜头 + 1 个录屏镜头）。
- **MiSans 补字**：npm 网页分片缺全角？～＝＋％、部分生僻字，浏览器会落到系统字体（和 AE 对不上，也不好看）。`ae/lib/fontmap.py --patch` 生成 `engine/fonts_patch.css`，用随包 .ttf 补上；`base.css` 引入。用到这些字的预览重出（问号等改成 MiSans 字形）。
- `brand.json` 1.8.1：Archivo 的 AE 字体名改为字体文件里真正的 PostScript 名 `ArchivoRoman-Black`（原来写的 `Archivo-Black` AE 找不到）。
- 配方示例文字：L-K24「箭头 = 动作」改半角等号；L-K26「用户变管理员」（原来最后一个字单独掉一行）。
- 文档：`ae/README.md` 重写、`docs/rules/AE包规范.md`（怎么生成、检查到什么程度、没重建的部分）、`CLAUDE.md`、`STYLE.md`、`README.md` 同步。

## 1.14.0 · 2026-11-27 · 视觉系统 1.8：画面丰富度
- 用户对照挖洞号的知识卡片，认为白帽志画面丰富度与美感有差距；先出 6 张改版候选（`docs/previews/rich/compare_1/2.jpg`），用户确认后改库。
- **装饰小字放宽**：每屏 ≤ 16、每张卡 ≤ 6（`brand.json` 1.8.0 → `type.decor`）；图解组件按一组元素算，只计入每屏上限（`pagecheck`）。`test_layouts` 同步。
- **线性图标库** `libs/icons/`：从 Lucide（ISC 许可，可商用）挑 68 个网安相关图标，`node tools/make_icons.js` 生成 `icons.js`（全局 `ICONS`），附许可文件。
- **信息卡新字段**：`en` 英文副标（keyword / define / stat / step / chip / tag / verdict / tier）、`icon` 线性图标（keyword / step / chip / tag）、step 的 `step`（编号写成「STEP 01 / 06」）、tier 的 `score`（CVSS 刻度条）、`render(..., { tilt })` 倾斜（用独立的 rotate 属性，不会被动效的 transform 覆盖）。
- **图解组件 8 个**：`ring` 圆环图、`flow` 徽章流转、`nest` 嵌套归属、`wall` 证据墙、`vtrack` 竖向进度、`layers` 分层结构（等距层板 + 引线标签）、`crowd` 一群里的一个、`zoom` 局部放大；`IC.callout` 引线标注。原来 4 个「待补组件」全部补齐。样例加进 `samples.json`（57 个），信息卡检查 A / B 场全部通过。
- **50 张知识卡片预览重出**（`tools/cards_preview.js`）：每个排版按 10–15 个元素重新填充——双语副标、图标、图解组件、引线、倾斜、氛围道具、光斑；新增整屏检查：装饰小字 ≤ 16、图解 / 标注 / 倾斜卡不出画面、不进章节进度条区。50 张全部通过。
- 终端卡的行区固定成独立合成层（`translateZ(0)`）：演示帧 D6 乱序渲染偶发 50+ 色阶的抗锯齿差异（4 次里 1 次），修复后连续 4 次一致。
- `STYLE.md` 新增 6.2 丰富度；`CLAUDE.md`、信息卡 / 排版 README、用户要求汇总同步。

## 1.13.0 · 2026-11-27 · 视觉系统 1.7：图片三类、SC02 铅笔漫画、素材尽量透明
- **图片分三类**（用户确认）：类别 1 实物贴纸（`real` 写实为核心、`anime` 高光版、`device` 手持手机）· 类别 2 意象插画（`sc02` 铅笔漫画模切贴纸）· 类别 3 氛围装饰（新增 `ambient` 写实虚化道具 + 程序化光斑）。`brand.json` → `imagery.categories` / `subject_rule` / `transparent`，版本 1.7.0。
- **SC02 改为铅笔漫画**：铅笔灰打底 + 一处克莱因蓝点缀（用户认可铅笔灰更高级）；提示词固定写「整个人物在画面内、四周留白」「物件不画成朱橙」。新增 `tools/diecut.py` 模切贴纸（默认 `--tone none` 保留铅笔灰，`--tone klein` 蓝调可选，`--crop` 先裁掉伸到边上的部分）。样张 6 张（`samples/sc02/`），三种色调对比 `docs/previews/styles/sc02_tone_compare.jpg`。
- **素材尽量透明**：`device` 改为「只有手和手机」的透明素材（抠图 → 调色 → `device_paste.py`，透明通道保留）。
- **停用**：`flat`（比喻交给 SC02）、`anime-scene`（整张带背景）；样张移除（git 历史里有）。`genimg.py` 支持停用某个做法。
- 类别 3：`samples/ambient/` 6 张；`grade.py --sat`；`base.css` 新增 `.amb.near` / `.amb.far`（渲染时虚化压暗）、`.stk.diecut`、`.bokeh`。镜头示意 `docs/previews/styles/categories_A.jpg`（实物贴纸 + 氛围道具）、`categories_B.jpg`（模切贴纸 + 光斑）。
- 生图清单模板加「类别」「要传达的意思」两列；`genimg_list.py` 检查类别和风格对得上、类别 2 必须写要传达的意思。
- 同步 `CLAUDE.md`、`STYLE.md` 6.1、`cards/images/README.md`、`docs/rules/`。

## 1.12.0 · 2026-11-27 · 视觉系统 1.6：顶部章节进度条区；P5 完成
- **顶部章节进度条区**（用户要求）：画面顶部 7% = 76px 留给章节进度条（用户剪辑时放置），内容和出血都不进这一条，内容从 y = 104 开始。`brand.json` → `layout.chapter_bar`（h 76、gap 28），`gen_tokens.py` 输出 `--chapter-h` / `--content-top`。
- `layout_lint`：顶部页边距改为 104，压到章节进度条区（含出血）报错；利用率按去掉这一条后的画面算。50 个排版整体下移（y 56–872 线性映射到 104–872，872 以下不动，按 8 对齐；S/M/L/XL 卡只移位置；标题保持原高度），全部通过、零提醒。自检加「压到章节进度条区」，夹具 L-T01 同步，90 项通过。
- 录屏演示 S1–S3 的窗口移到 y = 104 起；BG3 十字标的上排挪到 y = 168。预览和检查页用 `.chapter-zone` 画出这一条（正片、AE 包里不放），排版线框、信息卡、录屏预览全部重出。
- 白底卡（卡片白）里的编号 / 数字改炭黑（用户确认），不再用克莱因蓝。
- **P5 完成**：`flat` 几何插画样张 2 张、`device` 手持设备样张 2 张（预览 `docs/previews/styles/flat_device.jpg`）；新增 `tools/device_paste.py`（找白屏 → 四条边拟合直线求角 → 透视贴入截图，屏幕形状做遮罩，保留圆角和刘海）；新增生图清单模板 `docs/templates/生图清单模板.md` 和 `tools/genimg_list.py`（清单表格 → genimg 任务文件，停用风格直接报错）。
- `AE包规范.md`：章节进度条区不放内容图层（P6 检查工具会拦）。

## 1.11.0 · 2026-11-27 · P5 样张：写实 12 张 + 动漫 6 张
- `cards/images/samples/`：12 张陶瓷样张换成写实版（文件名不变：白帽、AI 芯片、盾牌、雷达、钥匙、公文包、甲虫、关锁、开锁、笔记本、楼、硬币），全部 `real` 预设 → 抠图 → `tools/grade.py`。旧陶瓷样张留在 git 历史（提交 bacc451 及以前）。
- 新增 `samples/anime/`：物件 4 张（芯片、钥匙、开锁、雷达，`anime` 预设，抠图 + 调色）+ 场景 2 张（金库门、机房走廊，新增 `anime-scene` 做法，只调色）。
- 重生 2 张：开锁（第一版锁梁抬得不明显）、动漫雷达（第一版光束出画、底座有杂笔触）。提示词和处理记录在 `samples/prompts.json`。
- 样张预览板 `docs/previews/sheet_stickers.jpg` 改为「写实 × 炭黑 / 奶油白 + 动漫」；信息卡样例、演示关键帧 D1–D10、`demo_F1–F4` 自动换上写实样张并重出，信息卡检查全部通过。
- 观察：暗色写实物件（锁、公文包、笔记本）在炭黑场上靠轮廓光撑住，但仍偏闷；正片里这类物件优先放在炭灰卡 / 卡片白卡上，或在提示词里加强轮廓光。

## 1.10.0 · 2026-11-27 · 视觉系统 1.5：高质感版、只出横屏、装饰小字层、BG3 工作台
- 用户确认：**本仓库暂时只出横屏**；**目前都用高质感版**；**装饰小字可以有**；「工作台」背景收进背景板库作 **BG3**。
- 背景板库新增 **BG3 炭黑·工作台**（A 场默认，BG1 改为备用）：底板 `BG3_bench_plate.png` + 点阵 `BG3_dots.svg` + 十字标 `BG3_marks.svg`；焦点组件 `BG3_focus_glow / rings / ticks.svg`（1000×1000），`BGLIB.mount(..., 'BG3', base, { focus: [x, y, scale] })` 放在主体后面，刻度每秒转 4°。参数在 `brand.json` → `background.bench`，`tools/make_backgrounds.js` 生成。
- 动效：`sweepSpin` 加可选参数 `deg_per_s`（网页 `BM` 和 AE `BMAE` 同步），焦点刻度用 4°/s；默认值不变，动效测试 102 项通过。
- 装饰小字层：`brand.json` → `type.decor`（替代 `type.kicker`）：每屏 ≤ 8 处、每张卡 ≤ 3 处，18–24px，不透明度 0.35–0.6；`base.css` 新增 `.mic`。`layout_lint`、`pagecheck`（信息卡 / 录屏共用）按新上限检查，自检改成「9 处装饰小字应报错」。
- 只出横屏：`brand.json` → `spec` 去掉 `portrait`，`layout_lint` 只接受 1920×1080 画布（自检加「竖屏应报错」）。
- 信息卡高质感化：炭黑场的炭灰卡 / 卡片白卡加细描边 + 深投影；炭灰卡里的编号、数字改奶油白（一屏一个朱橙焦点）。演示关键帧去掉标题色块、D6 的 admin 胶囊改炭灰，重出全部信息卡 / 录屏预览（背景改 BG3）。
- 规则：`CLAUDE.md`、`STYLE.md`、`AE包规范.md`、`制作流程.md`、`素材与视觉系统.md`、`用户要求汇总.md`、各库 README 同步。
- 未完成：演示关键帧里的贴纸仍是停用的陶瓷样张（等 P5 出写实样张后替换）；`docs/previews/demo_F1–F4` 是 1.0 时期的演示帧，仍用 BG1。

## 1.9.0 · 2026-11-27 · 视觉系统 1.4：图片风格改为写实为核心、动漫为辅
- 用户认为粘土 / 陶瓷元素拉低高级感。出了粘土 / 写实 / 动漫 × 芯片、锁、服务器的风格对比（`docs/previews/explore/styles_sheet.jpg`、`styles_D1v.jpg`、`styles_D1h.jpg`）后，用户确定：**写实为核心，动漫为辅**。
- `cards/images/styles.json`：新增 `real` 写实产品摄影（核心，名词实物化）和 `anime` 动漫光效（辅助，高光时刻，一屏最多一个）；`sticker` 陶瓷贴纸、`toy` 设计师玩具、`iso` 等距微缩标记为停用（同为粘土 / 陶瓷质感），保留条目和停用原因。
- 贴纸不再限制奶油白 / 克莱因蓝 / 朱橙三色，改为「统一调色」：新增 `tools/grade.py`（参数在 `brand.json` → `imagery.grade`），朱橙附近色相保留饱和度、其他色相压到一半，纯黑 → 炭黑、纯白 → 奶油白；用户素材仍保留原色。
- `tokens/brand.json` 1.4.0：删除 `sticker`（三色陶瓷规则），`imagery` 新增 `core` / `aux` / `retired` / `grade`。`gen_tokens.py`、`contrast_check.py`（17 项）通过。
- `tools/genimg.py`：默认拒绝停用的 preset（加 `--allow-retired` 才放行），说明里改成 real / anime 优先，并写明生成后抠图 + 统一调色。
- 写实的暗色物件放在炭黑场会被吃掉轮廓：`real` 提示词固定加暖色轮廓光，挑图时检查。
- 同期还出了「质感版」关键帧探索（`docs/previews/explore/compare_D1.jpg`、`compare_D6.jpg`、`phone_texture.jpg`），方向待用户拍板，未进视觉系统。
- 同步更新 `STYLE.md`、`cards/images/README.md`、`cards/README.md`、`README.md`（P5 进行中）、`SETUP.md`、`docs/rules/`。

## 1.8.0 · 2026-11-27 · P4 录屏组件（网页端）
- 新增 `libs/screencast/screencast.js` + `screencast.css`（全局 `SC`）：窗口、原片帧序列 + 时间重映射（慢放 / 定格）、推镜（聚焦区域留 10% 边距、原片不露边、全景顶对齐）、标注（框 / 下划线 / 聚光 + 标签 + 引线，屏幕坐标绘制，推镜时线宽字号不变）、放大光标 + 点击涟漪、打码（模糊 / 斜纹块）、联动引线到信息卡。全部是时间的函数，结构和 AE「窗口边框层 + 录屏预合成」一一对应，`SC.keyframes` 输出给 P6。
- 打码不用 `backdrop-filter`：实测推镜放大后会失效、露出原文；改成同一帧原片的模糊副本裁到该区域。自检量打码区边缘能量（< 同尺寸清晰文字的 25%，实测 3–12%），关掉模糊时这项会失败。
- 新增 `tools/make_demo_recording.js`（示意录屏，标「教学示例」，输出到 out/）和 `tools/screencast_check.js`（纯数学 43 项 + 3 个演示镜头 + 打码可读性 + 逐帧确定性；`--video` 渲染 6 秒带运动模糊的样片 `docs/previews/screencast/screencast_demo.mp4`）。
- 页面颜色检查抽成 `tools/lib/pagecheck.js`，信息卡和录屏标签共用；正在入场 / 退场的元素不查颜色。
- 逐帧确定性的容差统一为「最大差 ≤ 8 色阶记提醒」（运动中的文字偶发 Chromium 合成层抖动，实测最大 6 色阶）。
- 清单卡：字号同时按卡片宽度限制，窄卡里不再把短项目挤成两行。

## 1.7.0 · 2026-11-27 · P4 信息卡库（第二批，共 20 个）+ 背景板挂载器
- 新增 12 个信息卡：引用卡、清单卡、标签 / 胶囊、截图框、手机屏幕、AI 输出 vs 人工复核、岗位 / JD 卡、技能树节点、风险卡、结论卡、档位卡、放大镜（圆形）。清单打勾 / 箭头用 SVG 图标画；技能树节点按 state 自动选底色（now = 朱橙、lock = 虚线框新底色 `ghost`）。
- 用户要求：信息卡演示必须用白帽志固定的背景板。新增 `libs/backgrounds/backgrounds.js`（`BGLIB.mount` 挂底板 PNG + 雷达线 + 扫描扇区并加场景类，`BGLIB.animate` 让扇区按 `sweepSpin` 旋转）。演示关键帧和样例页全部改用它；之前只用了 CSS 渐变 + 雷达线，缺底板和扫描扇区。
- 样例页改成一页一个 1920×1080 真实画面（BG1 / BG2），共 44 个样例；存成 1280×720 控制体积。演示关键帧增加到 10 张（D5–D10 覆盖新组件），手机竖屏模拟分两张。
- 自检：色块扫入的底色按 `--sweep` 取；L 号卡的容量写进组件说明（引用卡出处 ≤ 12 字、JD 卡 L 放 2 个要求），放不下照样报错。

## 1.6.0 · 2026-11-27 · 视觉系统 1.3：苹果式圆角
- 用户要求信息卡加苹果式圆角。`tokens/brand.json` 新增 `shape`（v1.3.0），`gen_tokens.py` 生成 `--r-*` 变量：信息卡半径 = 短边 × 12%（28–64px），窗口 / 终端 36px，小块 20px，字幕底板 18px，行内色块 0.22em，对话气泡 0.72em。
- 应用到：信息卡（`infocards.css` / `infocards.js` 按槽位算半径）、`base.css` 的 `.card` `.blk` `.aux` 和字幕底板 `.sub`，全片统一。贴纸、录屏原片、背景板不加圆角。
- 试过真正的连续曲率（CSS `corner-shape: squircle`）：Chromium 逐帧渲染不稳定（同一时间点乱序渲染差 6–8 个色阶，4 次里有 3 次不一致），换成圆弧圆角后 4 次全部一致；AE 圆角矩形本来就是圆弧，网页和 AE 能对上。所以 `shape.corner = round`。
- 圆弧圆角在运动中偶发几颗像素的抗锯齿差异（实测 6 颗、≤ 8 色阶，肉眼不可见）：`infocard_check.js` 改为逐像素比，≤ 64 颗且 ≤ 32 色阶记提醒，超过算失败。
- 终端卡用窗口圆角 36px（比信息卡小一档）。
- 对比度 17 项、动效 104 项、排版 89 项、信息卡全部检查仍然通过；预览图（含 1.0 演示帧 F1–F4）已重出。

## 1.5.0 · 2026-11-27 · P4 信息卡库（第一批）
- 新增信息卡库 `cards/infocards/`（全新编写）：`infocards.css` + `infocards.js`（`IC.render` / `IC.fit` / `IC.animate` / `IC.spec`）。第一批 8 个：标题组、关键词卡、定义卡、数字卡、步骤卡、对比芯片、终端卡、AI 对话卡。
- 6 种底色（card / lit / hot / aux / dark / none），每种自带重点字和色块配色；行内标记 `[[色块]]` `{{重点字}}` `` `等宽` ``。
- 字号按槽位算、自动缩到放得下，下限 52px（标题 104）；动效只用 P2 预设，三个拍点 in / emph / out。
- 新增 `tools/infocard_check.js`：A/B 两场景逐张检查放得下、字号、实际渲染的字色 / 底色（禁用组合、对比 ≥ 4.5、色板内）、逐帧确定性，含反例；输出样例板、4 张演示关键帧（L-K08 / L-K22 / L-K10 / L-K21）和手机竖屏模拟。
- `engine/base.css`：`.bg-layer` 加 `transform: translateZ(0)`。背景线稿层上面的卡片动起来时，会按渲染历史重新栅格化，同一时间点乱序渲染差 1–8 个色阶；固定成独立合成层后一致（`test_motion` 104 项仍全部通过）。
- 对比芯片默认 tone 为 card；克莱因蓝大色块只用在 B 场或小片（用户偏好：炭黑场里不放大块蓝色）。

## 1.4.0 · 2026-11-27 · P3 排版库
- 挖洞号 49 张卡的构图全部迁成白帽志排版：`cards/layouts/L-K01…L-K30`、`L-N01…L-N25`（N12 拆成口播态 `L-N12A` / 换底态 `L-N12B`），共 50 个，全部通过 `layout_lint`，零提醒。只借构图，没有带挖洞号的样式、素材、样例文案和角色。
- 迁移做法：删掉 IP 角标区、HUD、人物小窗；标题移到左上或左侧中线；主体 ≥ 45%、内容铺开 ≥ 70%；带字槽位底边停在 y = 872；原 A-roll 人物位改成大素材位 `person_optional`；原「品牌固定角色」改成本期现生成。
- 线框预览 `cards/layouts/previews/*.jpg` + 总览板 `docs/previews/layouts/sheet.jpg`。
- `layout_lint`：新增 `group`（一组元素的范围，可整体当主体）、`shape: circle`；信息卡默认带底；`custom` 尺寸改为 8 的倍数（1792 宽不能被 48 整除）；`over` 指向后面的槽位时提醒；内容利用率按外接范围算（用户确认）。自检扩到 89 项。

## 1.3.1 · 2026-11-27 · P3 排版库（第一步：工具）
- 新增 `tools/layout_lint.py`：边界 / 出血、字幕安全区（底部居中 1560×84，距底 104）、字号（标题 ≥ 104、文字 ≥ 52）、一屏一个标题、英文小标注 ≤ 1、尺寸档、录屏宽度、人物小窗、配色禁用组合与对比度、色块面积、利用率（主体并集 ≥ 45%，内容外接范围 ≥ 70%）。数值全部从 `brand.json` 读。
- 新增 `tools/layout_preview.js`：线框预览（A 炭黑场配色，字按真实字号画）+ 总览板。
- 新增 `tools/test_layouts.py` 自检（33 项）和测试夹具 `tools/fixtures/layouts/L-T01.json`。
- `cards/layouts/README.md`：写清 `layout.json` 全部字段、检查规则、预览图例；新增槽位类型 `screen`（录屏窗口）。
- 49 个构图在 1.4.0 迁入。

## 1.3.0 · 2026-11-27 · P2 动效库
- 新增动效参数 `tokens/motion.json`（唯一数值来源）：6 条贝塞尔缓动、5 档时长、17 个预设参数。`tools/gen_tokens.py` 同时生成 `engine/motion/tokens.js`（网页）和 `ae/motion_data.jsx`（AE），并拦截 AE 无法精确还原的曲线。
- 新增网页动效库 `engine/motion/motion.js` + `motion.css`（全新编写，不含 lieflat 代码）：入场 rise / maskUp / drop / unfold，强调 underline / blockSweep / countUp / ringDraw，退场 sink / maskDown，转场 flash / fieldWipe / radarSweep / stickerPush，常驻与镜头 sweepSpin / slowPush / hold。
- 新增 AE 动效库 `ae/motion_ae.jsx`（ES3）：每个预设都有 AE 写法；贝塞尔曲线精确换算成关键帧速度 + 影响。
- 新增自动测试 `tools/test_motion.js`（104 项）：曲线、预设、网页↔AE 一致（最大偏差约 2×10⁻⁵）、ES3 语法、演示页逐帧确定性。
- 新增 5 秒样片 `docs/previews/motion/motion_demo.mp4`（源文件 `docs/previews/src/motion_demo.html`）和关键帧对照。
- `engine/render_mb.js`：渲染前先解码全部图片，保证逐帧确定。
- 踩坑记录：`will-change` 会让逐帧结果依赖渲染历史，已写进动效库说明。

## 1.2.0 · 2026-11-26 · 知识卡片板块、SC02
- 知识卡片板块 `cards/`：排版 `cards/layouts/`、信息卡 `cards/infocards/`、图片 `cards/images/`（原 `libs/imagery` + `libs/stickers`）、配方 `cards/recipes/` 放在同一个文件夹；新增 `cards/README.md` 说明三者关系和与挖洞号卡片的对应。
- 新增图片风格 **SC02 · 蓝调漫画**（`sc02-line` 蓝线漫画、`sc02-duo` 黑白漫画 → 蓝调双色），样张预览 `docs/previews/styles/SC02.jpg`；风格支持 `variants`，preset 写成 `风格-做法`。
- 陶瓷贴纸后缀从 `brand.json` 移入 `cards/images/styles.json`；`tools/genimg.py` 全部风格从 `styles.json` 读。
- 修复：被误清空的贴纸说明从历史找回，合并进 `cards/images/README.md`。

## 1.1.3 · 2026-11-26 · 图片风格提示词库、期号 BM、MiSans 入库
- 图片素材库改为风格提示词库 `libs/imagery/styles.json`：`toy` 设计师玩具角色、`tone` 双色调摄影、`iso` 等距微缩场景、`device` 手持设备实拍、`flat` 几何平面插画；不定固定角色，图片每期现生成。`tools/genimg.py` 的 preset 直接读这些风格。`brand.json` → `imagery.styles_file`。
- 期号前缀 `BM`（`BM01`），`EPISODES.md`、归档标签示例同步。
- MiSans Medium / Bold / Heavy TTF 放进 `fonts/`（用户确认商用授权，附 `MiSans_授权说明.md`）；`brand.json` → `font.cn.bundled = true`。

## 1.1.2 · 2026-11-26 · 分支清理
- PR #1 合并后删除分支 `ref/ae-from-aiwei-vs2`、`candidate/imagery`；其内容保存在提交 `adbbc35`（`main` 历史中）。文档里的分支名改为指向该提交，并附取回命令。

## 1.1.1 · 2026-11-26 · 仓库结构
- 不设品牌素材层：删除 `libs/stickers/brand/`、`libs/imagery/wh/` 和「品牌贴纸可跨期」的规则；图片素材每期由用户提供或现生成。`brand.json` 去掉 `sticker.brand`。
- `main` 只保留最新两期工程，更早的打标签 `ep/<期号>` 归档（`制作流程.md`、`EPISODES.md`）。
- 挖洞号 AE 参考实现移到分支 `ref/ae-from-aiwei-vs2`；图片素材库候选样张、演示帧 F5 / F6、图片素材库预览板移到分支 `candidate/imagery`。演示页回到 F1–F4。

## 1.1.0 · 2026-11-26 · 空间利用率 + 图片素材库 + 录屏组件
- 核心目标写进 `CLAUDE.md` / `STYLE.md`：知识可视化（图片 + 动效 + 录屏的综合动画）。
- 版式：页边距 96 → 64px（左右）/ 56px（上下），允许出血；明确不做人物小窗；新增利用率底线（主体 ≥ 45%，内容 ≥ 70%，录屏宽 85–94%）。`brand.json` → `layout.margin_y / bleed / pip / utilization`。
- 新增图片素材库 `libs/imagery/`：WH 白帽角色线 + TONE 双色调摄影线（候选样张 5 张 + 黑白原图 2 张，待用户确认）。`brand.json` → `imagery`。
- 新增 `tools/duotone.py`（渐变映射：炭黑 → 朱橙 / 克莱因蓝 → 奶油白）。
- 新增录屏组件规划 `libs/screencast/`。
- 排版库：A-roll 人物位默认改为素材位（`person_optional`）。
- 演示页加 F5（双色调章节卡）、F6（录屏 + 标注 + 白帽角色），原有 4 帧改为 64px 页边距；新增图片素材库预览板。
- 主页背景板：用户选方案 A（自行按新配色修改），视频不引入酒红 + 金。

## 1.0.0 · 2026-11-26 · P1 骨架
- 建仓：目录结构、`CLAUDE.md`、`STYLE.md` 1.0、`docs/rules/`（4 份细则）、决策记录。
- 视觉系统定稿：
  - 配色：炭黑 `#16130F` 主场 + 朱橙 `#FF5A1F` 核心 + 克莱因蓝 `#002FA7` 辅助；奶油白 `#F5EEDF`、炭灰 `#2B2520`、卡片白 `#FFFBF3`。
  - 两种场景（A 炭黑场 / B 奶油白场）+ 闪切；三条禁用组合。
  - 字体：得意黑、MiSans、Archivo Black、IBM Plex Mono。
  - 简约版式：不留角标位，不做 HUD / 时间码 / 编号 / 进度条。
- `tokens/brand.json` 作为唯一数值来源；`tools/gen_tokens.py` 生成 `engine/tokens.css`；`tools/contrast_check.py` 检查 17 项配色组合（全部通过）。
- 背景板库：BG1 炭黑·雷达、BG2 奶油白·纸面、FX 朱橙 / 蓝闪切（底板 PNG + 动态层 SVG），`tools/make_backgrounds.js` 生成。
- 字体文件：得意黑、Archivo Black（由可变字体固定为 900）、IBM Plex Mono Medium / SemiBold，附 OFL 许可。MiSans 待确认授权，暂不随仓库分发。
- 迁移自 `aiwei-vs2` 的自有工具：渲染（`render.js`、`render_mb.js`、`render_alpha.js`、`mb_encode.sh`、`boardshot.js`、`shots_v2.js`）、音效合成（`sfx.py`）、语音识别、口播抠像；`genimg.py` 改成白帽志贴纸预设；`cutout.py` 加了 `--fill-holes` 和残影清理。AE 工具放在 `ae/_from_aiwei-vs2/`，待 P6 改造。
- 贴纸样张 12 张（`libs/stickers/samples/`，金色点缀版，不进正片）。
- 预览：配色、背景板、贴纸预览板，4 张演示关键帧，手机竖屏模拟（`tools/build_previews.js` 生成）。
