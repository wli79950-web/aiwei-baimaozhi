# 竖屏镜头配方表

> 由 `recipes.json`（v1.0.0，2026-11-29）生成，不要手改：`python3 tools/recipes_md.py`。
>
> 竖屏镜头配方表（1.10）：竖屏知识卡片 = 竖屏排版（cards_v/layouts/）+ 信息卡（和横屏共用 cards/infocards/）+ 图片 + 动效。只能用在竖屏期（episode.json 写 "orientation": "portrait"）。示例内容是示意，图片是风格样张（不进正片）。

选配方的顺序：先看这句口播要讲的是什么（「用来讲」一列），再看场景和焦点；示例镜头直接改文字和图片就能用。

| 配方 | 名称 | 用来讲 | 场景 | 焦点 | 图片 | 组件 | 预览 |
|---|---|---|---|---|---|---|---|
| `L-V01` | 竖屏 · 封面钩子 | 开场：第一帧就给出主题和一个能看懂的物件 | A | m1 焦点光晕 | 1 实物贴纸、3 氛围装饰 | title、stat | [看图](../../docs/previews/cards_v/L-V01.jpg) |
| `L-V02` | 竖屏 · 英雄物件 + 标签 | 一个关键物件，周围标出它的几个要点（门槛、配置、组成） | A | m1 焦点光晕 | 1 实物贴纸、3 氛围装饰 | title、tag | [看图](../../docs/previews/cards_v/L-V02.jpg) |
| `L-V03` | 竖屏 · 步骤纵列 | 步骤、流程（3–4 步），自上而下读 | A | c3 hot | 1 实物贴纸 | title、step | [看图](../../docs/previews/cards_v/L-V03.jpg) |
| `L-V04` | 竖屏 · 上下对比 | 二选一对比：上面是对照项，下面是判断（焦点） | A | c2 hot | 1 实物贴纸 | title、chip | [看图](../../docs/previews/cards_v/L-V04.jpg) |
| `L-V05` | 竖屏 · 录屏 + 讲解卡 | 实操录屏：上面标题，中间录屏窗口（推镜 / 框选），下面一张卡讲这一步的要点 | A | s1 框选 | 用户录屏 / 截图、1 实物贴纸 | title、shot、keyword | [看图](../../docs/previews/cards_v/L-V05.jpg) |
| `L-V06` | 竖屏 · 大数字 | 一个关键数字或状态码，背后压一张相关截图 | A | lines 橙短线 | 用户素材 | — | [看图](../../docs/previews/cards_v/L-V06.jpg) |
| `L-V07` | 竖屏 · 手机屏幕 | 证据、通知、截图放进手机（竖屏里手机可以放得很大） | A | m1 焦点光晕 | 1 实物贴纸（device） | title、chip | [看图](../../docs/previews/cards_v/L-V07.jpg) |
| `L-V08` | 竖屏 · 反转大字 | 反差：你以为 A，其实是 B（后词撑满宽度） | A | lines 橙分割线 | 3 氛围装饰 | — | [看图](../../docs/previews/cards_v/L-V08.jpg) |

## 动效节奏

- **`L-V01` 竖屏 · 封面钩子**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-V02` 竖屏 · 英雄物件 + 标签**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-V03` 竖屏 · 步骤纵列**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-V04` 竖屏 · 上下对比**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-V05` 竖屏 · 录屏 + 讲解卡**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-V06` 竖屏 · 大数字**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-V07` 竖屏 · 手机屏幕**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-V08` 竖屏 · 反转大字**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻

## 怎么用

```bash
node tools/cards_preview.js --portrait            # 全部竖屏配方 + 总览 docs/previews/cards_v/sheet_*.jpg + 手机模拟 phone.jpg
node tools/cards_preview.js --portrait L-V09     # 只出这几条
```
- 竖屏配方只能用在竖屏期（episode.json 写 `"orientation": "portrait"`）；信息卡和横屏共用 `cards/infocards/`。
- 一期的镜头表里每个镜头从配方的 `example` 改 `fill` / `cue` / `sub`；`ae/build_ae.py` 和网页渲染读同一份镜头描述。
