# 艾唯白帽志 · 视觉系统 1.2

「艾唯白帽志」（AI 挖洞、攻防技术、网安就业）的视频视觉系统和制作工具链：横屏 1920×1080 / 竖屏 1080×1920（竖屏单独成期，1.10 起）· 60fps · HTML 逐帧渲染 + AE 分层重建包。

核心目标：**知识可视化** —— 把抽象知识用「图片（贴纸 / 图片素材库 / 用户素材）+ 动效 + 用户录屏」的综合动画讲清楚，并带来惊艳的视觉体验。

- 规范：`CLAUDE.md`（硬规则）· `STYLE.md`（视觉系统）· `docs/rules/`（制作细则，按需读）· `docs/decisions/`（决策记录）
- 唯一数值来源：`tokens/brand.json`（改完跑 `python3 tools/gen_tokens.py` 和 `python3 tools/contrast_check.py`）
- 上手：`SETUP.md`；预览：`docs/previews/`；版本：`CHANGELOG.md`；作品台账：`EPISODES.md`

## 新会话开场白（复制即用）
> 按「艾唯白帽志 · 视觉系统 1.2」制作第 BM0N 期。先读 CLAUDE.md、STYLE.md、docs/rules/用户要求汇总.md、EPISODES.md，运行 SETUP.md 装好环境，再看我发的口播和脚本。

## 目录
| 目录 | 内容 |
|---|---|
| `tokens/` | `brand.json`：色值、场景配色、字体、字号、网格、背景板、贴纸预设 |
| `engine/` | `tokens.css`（自动生成）、`base.css`、渲染与运动模糊、音效合成；`motion/` 动效库（P2） |
| `libs/backgrounds/` | 背景板库：底板 PNG + 动态层 SVG |
| `libs/icons/` | 线性图标库（Lucide 子集，ISC 许可）：`node tools/make_icons.js` 生成 `icons.js` |
| `cards/` | **知识卡片板块** = 图片 + 排版 + 信息卡（见 `cards/README.md`） |
| `cards/images/` | 图片：风格提示词 `styles.json`（写实 `real` 为核心、动漫 `anime` 为辅，另有 SC02、tone、device、flat……持续扩充）；图片每期现生成，抠图后过 `tools/grade.py` 统一调色 |
| `cards/layouts/` | 排版（P3）：由挖洞号 49 张卡的构图迁来，横屏 50 个 `layout.json` + 线框预览，只含构图和槽位，持续扩充 |
| `cards_v/` | 竖屏知识卡片（1.10）：竖屏排版 `layouts/`（58 个：14 个竖屏原创 + 44 个横屏孪生）+ 竖屏配方 `recipes/`（66 条，和横屏叙事功能一一对应）；信息卡和横屏共用 `cards/infocards/` |
| `cards/infocards/` | 信息卡（P4），持续扩充 |
| `cards/recipes/` | 配方（P6）：叙事功能 → 排版 + 信息卡 + 图片 + 动效，`recipes.json` 横屏 58 条 + 竖屏 8 条；每条的示例镜头就是预览 |
| `libs/screencast/` | 录屏组件（P4）：窗口、推镜、标注、光标、打码、联动 |
| `engine/shot.js` | 镜头运行时（P6）：一份镜头描述 → 网页预览 / MP4 / AE 包 |
| `ae/` | AE 包工具（P6）：`python3 ae/build_ae.py <期目录>` 一键出分层 AE 重建包 + 还原对比 + 模拟测试；演示 `ae/examples/demo/` |
| `tools/` | 生图、抠图、双色调、对比度检查、生成 tokens / 背景板 / 预览、语音识别、口播抠像 |
| `fonts/` | 得意黑、Archivo Black、IBM Plex Mono（SIL OFL 1.1，附许可）；MiSans Medium / Bold / Heavy（小米许可，用户已确认商用） |
| `episodes/` | 每期一个目录；`main` 只保留最新两期，更早的打标签 `ep/<期号>` 归档 |
| `docs/` | 规则、决策、预览 |

## 建设进度
| 阶段 | 内容 | 状态 |
|---|---|---|
| P1 骨架 | 目录、规范、`brand.json`、背景板库、字体、迁移工具、对比度检查、预览 | ✅ 2026-11-26 |
| P1.1 | 空间利用率规则、图片素材库候选、录屏组件规划、双色调工具 | ✅ 2026-11-26 |
| P2 动效库 | 自写动效预设 + AE 对应写法 + 5 秒样片 + 自动测试 | ✅ 2026-11-27（音色重做待办） |
| P3 排版库 | 49 张卡构图 → `layout.json` + 线框预览 + `layout_lint` | ✅ 2026-11-27（50 个排版，全部通过检查） |
| P4 信息卡库 + 录屏组件 | 首批约 20 个组件 × A/B 场景；录屏窗口 / 推镜 / 标注 / 打码 / 联动 | ✅ 2026-11-27（信息卡 20 个 + 录屏组件网页端；AE 端在 P6） |
| P5 素材库 | 写实 / 动漫风格定稿（陶瓷贴纸停用）、`real` 12 + `anime` 6 + `flat` 2 + `device` 2 样张、`device_paste.py`、生图清单模板 + `genimg_list.py` | ✅ 2026-11-27 |
| P6 配方表 + AE | 镜头运行时、配方表 56 条、AE 导出器 + 运行库 + `build_ae.py` 分层检查 + 模拟测试、录屏 AE 预合成、演示包 | ✅ 2026-11-28（没在真 AE 里测过） |
| 1.10 竖屏 | 竖屏 1080×1920 规格、背景板 `_v`、竖屏排版 8 个 + 配方 8 条、竖屏检查、手机模拟、竖屏 AE 包（演示期 `ae/examples/demo_v`） | ✅ 2026-11-29（没在真 AE 里测过） |
| P7 试做一期 | 30–60 秒完整流程 | 待做 |

## 不在 main 当前版本里、但保存在历史中的内容
`main` 上只有已确认的东西。下面的内容暂时不用，保存在提交 `adbbc35`（`main` 的历史里），需要时取回（浅克隆先 `git fetch --depth=10 origin main`）：

| 内容 | 位置 | 取回命令 | 什么时候进 main |
|---|---|---|---|
| 挖洞号 AE 工具的参考实现（写死了挖洞号的颜色、字体、HUD） | `ae/_from_aiwei-vs2/` | `git checkout adbbc35 -- ae/_from_aiwei-vs2` | 不再进 main：P6 已按白帽志重写成 `ae/`（模拟测试由它改造） |
| 图片素材库 `toy` / `tone` 样张、演示帧 F5 / F6、图片素材库预览板 | `libs/imagery/candidates/`、`docs/previews/` | `git checkout adbbc35 -- libs/imagery/candidates` | 不再进 main（不设品牌层），需要参考时取回 |

> 本仓库不含 lieflat code video 的任何代码；所有动效自写。与「艾唯说挖洞」（`aiwei-vs2`）的素材完全隔离。不设品牌素材层，图片素材每期由用户提供或现生成。
