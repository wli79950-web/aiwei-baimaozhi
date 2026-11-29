# 竖屏镜头配方表

> 由 `recipes.json`（v1.2.0，2026-11-29）生成，不要手改：`python3 tools/recipes_md.py`。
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
| `L-V09` | 竖屏 · 动态大字 | 一句有冲击力的话：逐词跟口播弹出，关键词放大 / 色块 | A | c1 [[判断]] 色块 | 1 实物贴纸（可省）、3 氛围装饰 | kinetic | [看图](../../docs/previews/cards_v/L-V09.jpg) |
| `L-V10` | 竖屏 · 公式竖排 | 把一个结论拆成公式：A × B × C = 结果 | A | 结果项 hot | — | title、formula | [看图](../../docs/previews/cards_v/L-V10.jpg) |
| `L-V11` | 竖屏 · 漏斗 | 逐层筛选 / 转化：从多到少，最后剩下的那层是重点 | A | 最底层 hot | — | title、funnel | [看图](../../docs/previews/cards_v/L-V11.jpg) |
| `L-V12` | 竖屏 · 四象限 | 两个维度把对象分成四类，点出该选的那一格（点从一格滑过去） | B | pick 格 + 移位的点 | — | title、matrix | [看图](../../docs/previews/cards_v/L-V12.jpg) |
| `L-V13` | 竖屏 · 飞轮 | 循环 / 增长飞轮：几个环节首尾相接，转起来越来越快 | A | hot 节点 | — | title、cycle、tag | [看图](../../docs/previews/cards_v/L-V13.jpg) |
| `L-V14` | 竖屏 · 柱状对比 | 前后 / 两种做法的数量对比：柱子长出来 + 数字滚动 | A | hot 柱 | — | title、bars、tag | [看图](../../docs/previews/cards_v/L-V14.jpg) |
| `L-VK01` | 竖屏 · 票据档位 | 有档位、有价格（3–5 档） | B | c2 | 1 实物贴纸 | tier、title | [看图](../../docs/previews/cards_v/L-VK01.jpg) |
| `L-VK02` | 竖屏 · 圆环定义 | 由哪几类组成（3–6 类） | A | c1 | 1 实物贴纸 | keyword、ring、title | [看图](../../docs/previews/cards_v/L-VK02.jpg) |
| `L-VK03` | 竖屏 · 目标档案 | 定目标、定范围 | B | l1 | 证据截图、1 实物贴纸 | list、shot、tag、title | [看图](../../docs/previews/cards_v/L-VK03.jpg) |
| `L-VK04` | 竖屏 · 徽章关系 | 谁和谁之间发生了什么（3 个角色） | A | c1 | — | flow、title | [看图](../../docs/previews/cards_v/L-VK04.jpg) |
| `L-VK05` | 竖屏 · 手持关键词 | 一个名词是什么 | A | — | 2 意象插画、3 氛围装饰 | keyword | [看图](../../docs/previews/cards_v/L-VK05.jpg) |
| `L-VK06` | 竖屏 · 原文 + 译文 | 引用原文、公告 | B | [[ ]] 色块 | 证据截图、1 实物贴纸 | quote、shot | [看图](../../docs/previews/cards_v/L-VK06.jpg) |
| `L-VK08` | 竖屏 · 编号网格 | 步骤、流程（3–6 步） | A | c3 | 1 实物贴纸 | step、title、vtrack | [看图](../../docs/previews/cards_v/L-VK08.jpg) |
| `L-VK09` | 竖屏 · 证据墙 | 证据、截图（3–5 张） | A | — | 证据截图 | title、wall | [看图](../../docs/previews/cards_v/L-VK09.jpg) |
| `L-VK10` | 竖屏 · 对比双芯片 | 二选一对比 | A | c2 | 1 实物贴纸、3 氛围装饰 | chip | [看图](../../docs/previews/cards_v/L-VK10.jpg) |
| `L-VK11` | 竖屏 · 侧向跟读大字 | 一句话分左右两半说完 | A | {{ }} 重点字 | 2 意象插画、3 氛围装饰 | — | [看图](../../docs/previews/cards_v/L-VK11.jpg) |
| `L-VK12` | 竖屏 · 引语短标签 | 复述一句原话（2–4 条） | A | — | 2 意象插画、3 氛围装饰 | tag | [看图](../../docs/previews/cards_v/L-VK12.jpg) |
| `L-VK14` | 竖屏 · 暗底三连字 | 递进三步 | A | {{ }} 重点字 | 证据截图 | — | [看图](../../docs/previews/cards_v/L-VK14.jpg) |
| `L-VK21` | 竖屏 · 侧板关系链 | 谁 → 做了什么 → 结果（主体不离开画面） | A | — | 1 实物贴纸、3 氛围装饰 | list | [看图](../../docs/previews/cards_v/L-VK21.jpg) |
| `L-VK22` | 竖屏 · 前后对照板 | 修复前 / 后、改动前 / 后（同一个输入） | B | [[ ]] 色块 | — | term、title | [看图](../../docs/previews/cards_v/L-VK22.jpg) |
| `L-VK23` | 竖屏 · 并排证据板 | 看完证据，下判断 | A | [[ ]] 色块 | 2 意象插画 | tag、term、title | [看图](../../docs/previews/cards_v/L-VK23.jpg) |
| `L-VK24` | 竖屏 · 嵌套归属 | 归属、权限边界（租户 / 项目 / 资源） | A | {{ }} 重点字 | — | nest、title | [看图](../../docs/previews/cards_v/L-VK24.jpg) |
| `L-VK25` | 竖屏 · 排除法收束 | 排查原因、误区纠正（先排除，再给答案） | A | c1 | 2 意象插画、3 氛围装饰 | verdict | [看图](../../docs/previews/cards_v/L-VK25.jpg) |
| `L-VK26` | 竖屏 · 透视卡片队列 | 列举：能做什么、有几种方法（3–7 项） | A | c3 | 1 实物贴纸 | chip、keyword | [看图](../../docs/previews/cards_v/L-VK26.jpg) |
| `L-VK27` | 竖屏 · 开场三拍海报 | 设问式开场：主题 → 疑问 → 原文 | A | {{ }} 重点字 | 1 实物贴纸 | quote、title | [看图](../../docs/previews/cards_v/L-VK27.jpg) |
| `L-VK28` | 竖屏 · 原件分层摘录 | 一份报告 / 公告里有多条重点 | B | [[ ]] 色块 | 证据截图、1 实物贴纸 | quote、shot、stat | [看图](../../docs/previews/cards_v/L-VK28.jpg) |
| `L-VK30` | 竖屏 · 抓包字段放大 | 抓包、响应字段讲解 | A | [[ ]] 色块 | — | lens、tag、term | [看图](../../docs/previews/cards_v/L-VK30.jpg) |
| `L-VN01` | 竖屏 · 角色立牌 | 角色介绍（3 个角色） | B | — | 2 意象插画 | step、title | [看图](../../docs/previews/cards_v/L-VN01.jpg) |
| `L-VN04` | 竖屏 · 照片扇形 | 口播时补画面（3 张照片） | A | — | 1 实物贴纸、3 氛围装饰、证据截图 | shot | [看图](../../docs/previews/cards_v/L-VN04.jpg) |
| `L-VN05` | 竖屏 · 类型墙 | 由哪几类组成 / 一期的全貌（6 类） | A | c4 | 证据截图、1 实物贴纸 | step、title | [看图](../../docs/previews/cards_v/L-VN05.jpg) |
| `L-VN06` | 竖屏 · 剪报 | 案例速写（必须标「示意」或注明出处） | B | l2 | 证据截图 | shot、tag、title | [看图](../../docs/previews/cards_v/L-VN06.jpg) |
| `L-VN07` | 竖屏 · 插画海报 | 比喻：用一张插画讲一个名词 | A | — | 2 意象插画、3 氛围装饰 | — | [看图](../../docs/previews/cards_v/L-VN07.jpg) |
| `L-VN08` | 竖屏 · 爆炸分层 | 结构、原理、藏在哪层 | B | m1 | — | layers、title | [看图](../../docs/previews/cards_v/L-VN08.jpg) |
| `L-VN09` | 竖屏 · 斜面板时间线 | 步骤、流程（4 步，带图） | A | l4 | 证据截图 | shot、tag、title | [看图](../../docs/previews/cards_v/L-VN09.jpg) |
| `L-VN11` | 竖屏 · 同侧叠牌 | 先给对象，下一拍再给判断 | A | c2 | 1 实物贴纸、3 氛围装饰 | keyword、tag、verdict | [看图](../../docs/previews/cards_v/L-VN11.jpg) |
| `L-VN12A` | 竖屏 · 槽位标签 · 口播态 | 先在主体周围固定几个标签，再切全屏讲 | A | l6 | 1 实物贴纸、3 氛围装饰 | tag | [看图](../../docs/previews/cards_v/L-VN12A.jpg) |
| `L-VN12B` | 竖屏 · 槽位标签 · 换底态 | 标签原位不动，换底后中心展开 | B | l5、[[ ]] 色块 | 1 实物贴纸 | tag、verdict | [看图](../../docs/previews/cards_v/L-VN12B.jpg) |
| `L-VN13` | 竖屏 · 提问条 + 维度 | 一个问题拆成几个维度（3–6 个） | A | {{ }} 重点字 | 2 意象插画 | tag | [看图](../../docs/previews/cards_v/L-VN13.jpg) |
| `L-VN14` | 竖屏 · 让半屏证据板 | 边看主体边看证据（复盘） | A | c2 | 2 意象插画 | keyword、title | [看图](../../docs/previews/cards_v/L-VN14.jpg) |
| `L-VN15` | 竖屏 · 问号章节 | 第 N 步章节开场（几章共用一个容器） | A | {{ }} 重点字、bar 橙短线 | 1 实物贴纸、3 氛围装饰 | tag、title | [看图](../../docs/previews/cards_v/L-VN15.jpg) |
| `L-VN16` | 竖屏 · 主句 + 四角 | 一句结论 + 旁人的反应 | A | {{ }} 重点字 | 证据截图 | tag | [看图](../../docs/previews/cards_v/L-VN16.jpg) |
| `L-VN17` | 竖屏 · 主干 → 分支 | 先讲主线，再展开出事的分支 | B | l3 | — | keyword、step、tag、title | [看图](../../docs/previews/cards_v/L-VN17.jpg) |
| `L-VN18` | 竖屏 · 来源 → 分类 → 聚焦 | 引用标准 / 公告，并在分类里定位本期 | A | c2 | 1 实物贴纸 | tag、title | [看图](../../docs/previews/cards_v/L-VN18.jpg) |
| `L-VN19` | 竖屏 · 中轴物件串联 | 两个容易混的概念之间的关系 | B | [[ ]] 色块 | 1 实物贴纸 | tag | [看图](../../docs/previews/cards_v/L-VN19.jpg) |
| `L-VN20` | 竖屏 · 对象 + 两侧判断 | 一个对象，两个判断 | B | [[ ]] 色块 | 1 实物贴纸 | — | [看图](../../docs/previews/cards_v/L-VN20.jpg) |
| `L-VN21` | 竖屏 · 弧线清单 | 准备清单、门槛（5–6 项） | A | c2 | 1 实物贴纸 | step、title | [看图](../../docs/previews/cards_v/L-VN21.jpg) |
| `L-VN22` | 竖屏 · 一群里的一个 | 比喻：一群里有一个不一样 | A | — | — | crowd、tag、title、zoom | [看图](../../docs/previews/cards_v/L-VN22.jpg) |
| `L-VN23` | 竖屏 · 框选取证 | 证据只看一行 | B | {{ }} 重点字 | 证据截图 | shot、title、verdict | [看图](../../docs/previews/cards_v/L-VN23.jpg) |
| `L-VN24` | 竖屏 · 输入 → 输出 | 修复前后、关系式收尾 | B | [[ ]] 色块 | 1 实物贴纸 | term、title、tag | [看图](../../docs/previews/cards_v/L-VN24.jpg) |
| `L-VN25` | 竖屏 · 噪音 → 收束 | 一堆噪音，最后只剩一个结论 | B | — | 1 实物贴纸 | stat | [看图](../../docs/previews/cards_v/L-VN25.jpg) |
| `RV-AI-CHAT` | 竖屏 · AI 对话 | 演示怎么问 AI、AI 怎么答（提示词 → 回答 → 人来确认） | A | {{ }} 重点字 | 1 实物贴纸、3 氛围装饰 | chat | [看图](../../docs/previews/cards_v/RV-AI-CHAT.jpg) |
| `RV-AI-REVIEW` | 竖屏 · AI 输出 vs 人工复核 | 讲 AI 的结论哪些要人确认（逐条核对，划掉误报） | A | {{ }} 重点字 | — | review、title、tag | [看图](../../docs/previews/cards_v/RV-AI-REVIEW.jpg) |
| `RV-SKILL` | 竖屏 · 技能树 / 学习路线 | 就业、入门路线：已会 / 正在学 / 未解锁 | B | — | 1 实物贴纸 | skill、title、vtrack | [看图](../../docs/previews/cards_v/RV-SKILL.jpg) |
| `RV-JD` | 竖屏 · 岗位 JD 拆解 | 网安就业：一份 JD 拆成几条硬要求，标出最关键的一条 | A | [[ ]] 色块 | 2 意象插画、3 氛围装饰 | jd、tag、title | [看图](../../docs/previews/cards_v/RV-JD.jpg) |
| `RV-TOOLS` | 竖屏 · 工具对比 | AI 工具 / 安全工具横评：两样东西各适合干什么 | A | c2 | 1 实物贴纸、3 氛围装饰 | chip | [看图](../../docs/previews/cards_v/RV-TOOLS.jpg) |
| `RV-INTERVIEW` | 竖屏 · 面试题 | 就业：一道高频面试题 + 一句答题要点 | A | {{ }} 重点字 | 2 意象插画、3 氛围装饰 | quote、title | [看图](../../docs/previews/cards_v/RV-INTERVIEW.jpg) |
| `RV-STEP3` | 竖屏 · 三步大卡片流转（配贴纸） | 三步总览 / 复盘：大号步骤卡必须内嵌实物贴纸，避免大卡片只有小图标显空 | A | l3、lines 橙线 | 1 实物贴纸 | step | [看图](../../docs/previews/cards_v/RV-STEP3.jpg) |
| `RV-DECL` | 竖屏 · 权威声明横幅 + 引用卡 | 合规声明、底线强调（无原文截图时用克莱因蓝横幅卡填满上半屏） | B | [[ ]] 色块 | 1 实物贴纸 | keyword、quote | [看图](../../docs/previews/cards_v/RV-DECL.jpg) |

## 动效节奏

- **`L-V01` 竖屏 · 封面钩子**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-V02` 竖屏 · 英雄物件 + 标签**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-V03` 竖屏 · 步骤纵列**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-V04` 竖屏 · 上下对比**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-V05` 竖屏 · 录屏 + 讲解卡**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-V06` 竖屏 · 大数字**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-V07` 竖屏 · 手机屏幕**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-V08` 竖屏 · 反转大字**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-V09` 竖屏 · 动态大字**：逐词 pop（卡口播，times 写每个词的出现时间）→ 色块词出现后 0.22s blockSweep；贴纸 drop；背景动态常驻
- **`L-V10` 竖屏 · 公式竖排**：标题逐行 maskUp → 项和符号按顺序 pop（项 0.16s、符号 0.1s 错开）→ 结果项朱橙
- **`L-V11` 竖屏 · 漏斗**：标题逐行 maskUp → 漏斗自上而下逐层 pop（错开 0.14s）→ hot 层朱橙
- **`L-V12` 竖屏 · 四象限**：标题逐行 maskUp → 四格依次 pop → 强调拍：点从起点格 slide 到焦点格
- **`L-V13` 竖屏 · 飞轮**：标题逐行 maskUp → 中心 pop → 节点顺时针依次 pop → 结论标签 rise
- **`L-V14` 竖屏 · 柱状对比**：标题逐行 maskUp → 柱子依次 growUp + 数字 countUp → 结论标签 rise
- **`L-VK01` 竖屏 · 票据档位**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VK02` 竖屏 · 圆环定义**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VK03` 竖屏 · 目标档案**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VK04` 竖屏 · 徽章关系**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VK05` 竖屏 · 手持关键词**：卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VK06` 竖屏 · 原文 + 译文**：卡片 / 图解按槽位顺序 rise（错开 0.12s） → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VK08` 竖屏 · 编号网格**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VK09` 竖屏 · 证据墙**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VK10` 竖屏 · 对比双芯片**：卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VK11` 竖屏 · 侧向跟读大字**：贴纸 drop（落定回弹 2%） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VK12` 竖屏 · 引语短标签**：卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VK14` 竖屏 · 暗底三连字**：贴纸 drop（落定回弹 2%） → 文字 rise → 引线 / 标注在最后一个元素之后 0.15–0.25s 出现 → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VK21` 竖屏 · 侧板关系链**：卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 引线 / 标注在最后一个元素之后 0.15–0.25s 出现 → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VK22` 竖屏 · 前后对照板**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VK23` 竖屏 · 并排证据板**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VK24` 竖屏 · 嵌套归属**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VK25` 竖屏 · 排除法收束**：卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VK26` 竖屏 · 透视卡片队列**：卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VK27` 竖屏 · 开场三拍海报**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VK28` 竖屏 · 原件分层摘录**：卡片 / 图解按槽位顺序 rise（错开 0.12s） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VK30` 竖屏 · 抓包字段放大**：卡片 / 图解按槽位顺序 rise（错开 0.12s） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VN01` 竖屏 · 角色立牌**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VN04` 竖屏 · 照片扇形**：卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VN05` 竖屏 · 类型墙**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VN06` 竖屏 · 剪报**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VN07` 竖屏 · 插画海报**：贴纸 drop（落定回弹 2%） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VN08` 竖屏 · 爆炸分层**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VN09` 竖屏 · 斜面板时间线**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VN11` 竖屏 · 同侧叠牌**：卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VN12A` 竖屏 · 槽位标签 · 口播态**：卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 引线 / 标注在最后一个元素之后 0.15–0.25s 出现 → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VN12B` 竖屏 · 槽位标签 · 换底态**：卡片 / 图解按槽位顺序 rise（错开 0.12s） → 文字 rise → 引线 / 标注在最后一个元素之后 0.15–0.25s 出现 → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VN13` 竖屏 · 提问条 + 维度**：卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VN14` 竖屏 · 让半屏证据板**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VN15` 竖屏 · 问号章节**：标题逐行 maskUp → 贴纸 drop（落定回弹 2%） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VN16` 竖屏 · 主句 + 四角**：卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VN17` 竖屏 · 主干 → 分支**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 引线 / 标注在最后一个元素之后 0.15–0.25s 出现 → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VN18` 竖屏 · 来源 → 分类 → 聚焦**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 文字 rise → 引线 / 标注在最后一个元素之后 0.15–0.25s 出现 → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VN19` 竖屏 · 中轴物件串联**：贴纸 drop（落定回弹 2%） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VN20` 竖屏 · 对象 + 两侧判断**：贴纸 drop（落定回弹 2%） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VN21` 竖屏 · 弧线清单**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 文字 rise → 引线 / 标注在最后一个元素之后 0.15–0.25s 出现 → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VN22` 竖屏 · 一群里的一个**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 引线 / 标注在最后一个元素之后 0.15–0.25s 出现 → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VN23` 竖屏 · 框选取证**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VN24` 竖屏 · 输入 → 输出**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`L-VN25` 竖屏 · 噪音 → 收束**：卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 文字 rise → 引线 / 标注在最后一个元素之后 0.15–0.25s 出现 → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`RV-AI-CHAT` 竖屏 · AI 对话**：卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`RV-AI-REVIEW` 竖屏 · AI 输出 vs 人工复核**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`RV-SKILL` 竖屏 · 技能树 / 学习路线**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`RV-JD` 竖屏 · 岗位 JD 拆解**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`RV-TOOLS` 竖屏 · 工具对比**：卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 文字 rise → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`RV-INTERVIEW` 竖屏 · 面试题**：标题逐行 maskUp → 卡片 / 图解按槽位顺序 rise（错开 0.12s） → 贴纸 drop（落定回弹 2%） → 焦点（朱橙）在强调拍 blockSweep；类别 3 和背景动态常驻
- **`RV-STEP3` 竖屏 · 三步大卡片流转（配贴纸）**：三张大步骤卡依次 rise（错开 0.15s）→ 右上贴纸 drop → 串联引线画出 → 末卡 hot 朱橙焦点
- **`RV-DECL` 竖屏 · 权威声明横幅 + 引用卡**：顶部克莱因蓝横幅 rise → 下方引用卡 rise → 重点色块 blockSweep → 贴纸 drop

## 怎么用

```bash
node tools/cards_preview.js --portrait            # 全部竖屏配方 + 总览 docs/previews/cards_v/sheet_*.jpg + 手机模拟 phone.jpg
node tools/cards_preview.js --portrait L-V09     # 只出这几条
```
- 竖屏配方只能用在竖屏期（episode.json 写 `"orientation": "portrait"`）；信息卡和横屏共用 `cards/infocards/`。
- 一期的镜头表里每个镜头从配方的 `example` 改 `fill` / `cue` / `sub`；`ae/build_ae.py` 和网页渲染读同一份镜头描述。
