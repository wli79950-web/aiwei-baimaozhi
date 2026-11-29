#!/usr/bin/env python3
"""配方表 → 给人看的总表。横屏 cards/recipes/recipes.json → cards/recipes/recipes.md；竖屏 cards_v/recipes/recipes.json → cards_v/recipes/recipes.md（1.10 起横竖分开）。
改了任一 recipes.json 后重跑：python3 tools/recipes_md.py"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

for BASE, V in (('cards', False), ('cards_v', True)):
    D = json.load(open(os.path.join(ROOT, BASE, 'recipes/recipes.json'), encoding='utf-8'))
    L = ['# ' + ('竖屏镜头配方表' if V else '镜头配方表'), '', f'> 由 `recipes.json`（v{D["version"]}，{D["updated"]}）生成，不要手改：`python3 tools/recipes_md.py`。', '>',
         '> ' + D['note'], '', '选配方的顺序：先看这句口播要讲的是什么（「用来讲」一列），再看场景和焦点；示例镜头直接改文字和图片就能用。', '',
         '| 配方 | 名称 | 用来讲 | 场景 | 焦点 | 图片 | 组件 | 预览 |', '|---|---|---|---|---|---|---|---|']
    for r in D['recipes']:
        L.append(f"| `{r['id']}` | {r['name']} | {r['function']} | {r['scene']} | {'、'.join(r['focus']) or '—'} | {'、'.join(r['images']) or '—'} | {'、'.join(r['components']) or '—'} | [看图](../../{r['preview']}) |")
    L += ['', '## 动效节奏', '']
    for r in D['recipes']:
        L.append(f"- **`{r['id']}` {r['name']}**：{r['motion']}")
    if V:
        L += ['', '## 怎么用', '', '```bash', 'node tools/cards_preview.js --portrait            # 全部竖屏配方 + 总览 docs/previews/cards_v/sheet_*.jpg + 手机模拟 phone.jpg',
              'node tools/cards_preview.js --portrait L-V09     # 只出这几条', '```',
              '- 竖屏配方只能用在竖屏期（episode.json 写 `"orientation": "portrait"`）；信息卡和横屏共用 `cards/infocards/`。',
              '- 一期的镜头表里每个镜头从配方的 `example` 改 `fill` / `cue` / `sub`；`ae/build_ae.py` 和网页渲染读同一份镜头描述。', '']
    else:
        L += ['', '## 怎么用', '', '```bash', 'node tools/cards_preview.js L-K08 R-AI-CHAT   # 只出这几条的预览', 'node tools/cards_preview.js                  # 全部 + 总览板 docs/previews/cards/sheet_*.jpg', '```',
              '- 这里只有横屏配方；竖屏配方在 `cards_v/recipes/`。',
              '- 一期的镜头表（episode.json）里每个镜头写 `recipe: "L-K08"`，再覆盖 `fill` / `cue` 等字段；`ae/build_ae.py` 和网页渲染读同一份镜头描述。', '']
    open(os.path.join(ROOT, BASE, 'recipes/recipes.md'), 'w', encoding='utf-8').write('\n'.join(L))
    print(f'{BASE}/recipes/recipes.md：', len(D['recipes']), '条')
