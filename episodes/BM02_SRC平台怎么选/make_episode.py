#!/usr/bin/env python3
"""BM02 镜头表生成器：按《剪辑思路.md》把每个镜头写成 engine/shot.js 的镜头描述 → episode.json。
网页预览、分镜关键帧、AE 包（ae/build_ae.py）都读这一份。改镜头改这里，再重跑：
    python3 -I episodes/BM02_SRC平台怎么选/make_episode.py
时间轴来自音频转写（footage/segs.json）；镜头 dur 由相邻切点相减，总长 = 口播 117.995s。
字幕不压进画面（用户在剪映里放），另出 SRT（make_srt.py）。"""
import json, os

EP = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(EP))
REL = os.path.relpath(EP, ROOT).replace('\\', '/')            # episodes/BM02_SRC平台怎么选
G = lambda n: f'{REL}/assets/gen/bm02_{n}.png'               # 本期生图（抠图 / 调色 / 模切后）
SH = lambda n: f'{REL}/assets/shots/{n}.png'                  # 用户素材（logo、截图）
AMB = f'{REL}/assets/gen/bm02_'
TOTAL = 117.995
DIECUT = 'stk diecut'

def frames(name):
    d = os.path.join(EP, 'footage', 'frames', name)
    return len([f for f in os.listdir(d) if f.endswith('.jpg')]) if os.path.isdir(d) else 0

# 录屏原片（30fps 帧序列，footage/frames/<名>/）：宽、高
R_LDHZ, R_BT, R_ZONE, R_RULE = '浏览器搜漏洞盒子', '浏览器搜补天', '补天浏览企业SRC、专属SRC、公益SRC的视频', '补天规则页录屏'
REC = {R_LDHZ: (1920, 1080), R_BT: (1920, 1080), R_ZONE: (3070, 1768), R_RULE: (3070, 1636)}
# 打码（《打码清单.md》）：坐标是原片像素
BROWSER = [[112, 66, 1480, 48], [1808, 66, 56, 46], [0, 1006, 1920, 74]]          # 地址栏 + 搜索框热搜、头像、任务栏
BT_TOP = [[200, 8, 2295, 62], [2440, 98, 150, 56], [2950, 10, 90, 60]]             # 补天：地址栏 + 热搜、账号名、头像
QAX_LOGO = [[690, 1640, 280, 128]]                                                  # 企业 SRC 页里的奇安信 Logo
ZS_LOGOS = [[660, 965, 125, 125], [1190, 960, 130, 135], [1720, 955, 142, 142], [2256, 963, 140, 130]]  # 专属 SRC 厂商 Logo
RULE_LINKS = [[1378, 752, 512, 40], [1796, 1274, 630, 42]]                          # 规则页正文链接

def sc(name, rect, remap=None, push=None, ann=None, mask=(), enter=True, narrow=False):
    w, h = REC[name]
    base = {'rect': rect, 'src': {'type': 'frames', 'url': f'footage/frames/{name}/%05d.jpg', 'fps': 30, 'count': frames(name), 'w': w, 'h': h}}
    if enter: base['enter'] = {'at': 0}
    if narrow: base['narrow'] = True
    if remap: base['remap'] = remap
    if push: base['push'] = push
    if ann: base['ann'] = ann
    if mask: base['mask'] = [{'rect': list(r), 'mode': 'block'} for r in mask]
    return {'slot': 'sc', 'base': REL + '/', 'video': f'footage/src/图片和附件/{name}.mp4', 'spec': base}

def tag(text, tone='card', **k): return dict({'ic': 'tag', 'data': dict({'text': text}, **{a: b for a, b in k.items() if a in ('icon', 'en', 'dot')}), 'tone': tone}, **({'rect': k['rect']} if 'rect' in k else {}))
def lab(t, fs=52, cls='', rect=None): return dict({'t': t, 'fs': fs, 'cls': cls}, **({'rect': rect} if rect else {}))
def title(t, fs=104, rect=None, bar=False, kicker=None):
    d = {'title': t, 'fs': fs}
    if bar: d['bar'] = True
    if kicker: d['kicker'] = kicker
    return dict({'ic': 'title', 'data': d}, **({'rect': rect} if rect else {}))
def img(n, rect=None, cls=None, tilt=0):
    d = {'img': G(n)}
    if cls is not None: d['cls'] = cls
    if rect: d['rect'] = rect
    if tilt: d['tilt'] = tilt
    return d

WIN = [64, 104, 1792, 920]          # 录屏窗口：画面宽 93%
WIN_T = [64, 224, 1792, 800]        # 上面留一排区名签
TAG_ROW = [[64, 104, 560, 96], [680, 104, 560, 96], [1296, 104, 560, 96]]
OLD = -2.0                          # 上一个镜头已经在画面里的元素：入场时间放到镜头开始之前（切过来时已就位）

S = []
def shotdef(sid, t0, spec): S.append((sid, t0, spec))

# ① 开场钩子 ------------------------------------------------------------------
shotdef('S01', 0.0, {'layout': 'L-N10', 'fill': {
    't1': title('先搞懂\n平台怎么发钱', 104, [64, 232, 560, 288], bar=True, kicker='HOW SRC PAYS'),
    'm1': img('bounty_coins', [700, 104, 1000, 900]),
    'l1': tag('提交漏洞', icon='bug', rect=[64, 600, 400, 96]),
    'l2': tag('平台审核', icon='search-check', rect=[64, 728, 400, 96]),
    'l3': tag('发放赏金', icon='coins', rect=[64, 856, 400, 96])},
    'cue': {'t1': 0.2, 'm1': 0.4, 'l1': 2.0, 'l2': 2.5, 'l3': 3.0},
    'lines': [[264, 696, 264, 728], [264, 824, 264, 856], [464, 904, 760, 760]],
    'deco': [[64, 176, 'BOUNTY · 最快的捷径']], 'bokeh': [[1760, 220, 110], [1640, 900, 80]]})
shotdef('S02', 4.10, {'layout': 'L-N03', 'fill': {
    't1': title('80% 的新手\n白忙一场', 104, [64, 168, 704, 288], kicker='SUBMITTED, NOT PAID'),
    'c1': {'ic': 'shot', 'data': {'img': SH('notice_ignored'), 'title': '补天 · 漏洞状态通知', 'mark': [0.245, 0.64, 0.125, 0.08]}, 'rect': [64, 464, 704, 556]},
    'm1': img('phone_ignored', [880, 104, 900, 920])},
    'cue': {'t1': 0.15, 'm1': 0.5, 'c1': 1.9},
    'deco': [[64, 136, 'STATUS · IGNORED']], 'amb': [['paper', 1560, 760, 340, 300, 'near']]})
shotdef('S03', 8.80, {'layout': 'L-K10', 'fill': {
    'p1': None,
    'c1': {'ic': 'chip', 'data': {'name': '没选对平台', 'en': 'CAUSE 01 · PLATFORM', 'sub': '去哪儿交', 'icon': 'flag', 'img': G('signpost')}, 'tone': 'card'},
    'l1': lab('+', 72, 'num c'),
    'c2': {'ic': 'chip', 'data': {'name': '没摸透规则', 'en': 'CAUSE 02 · RULES', 'sub': '怎么才算数', 'icon': 'file-text', 'img': G('rulebook')}, 'tone': 'hot'},
    'l2': lab('原因 ①', 52, 'c'), 'l3': lab('原因 ②', 52, 'c')},
    'cue': {'c1': 1.75, 'l2': 2.0, 'l1': 2.6, 'c2': 2.9, 'l3': 3.2},
    'deco': [[160, 300, 'ROOT CAUSE · 根本原因就两个']], 'amb': [['clips', 1600, 120, 260, 230, 'far']]})

# ② 选平台 --------------------------------------------------------------------
shotdef('S04A', 13.30, {'layout': 'L-N15', 'fill': {
    'l1': tag('先解决原因 ①', 'aux', icon='flag', rect=[64, 148, 580, 96]),
    'l2': lab('没选对平台 → 选对', 52, 'dim', [64, 272, 784, 72]),
    't1': title('选{{平台}}', 192, [64, 360, 800, 288], bar=True),
    'k1': lab('STEP 01 · PICK A PLATFORM', 22, 'mic', [64, 672, 784, 36]),
    'l3': lab('新手优先：正规 SRC 平台', 54, '', [64, 744, 784, 88]),
    'm1': img('signpost')},
    'cue': {'l1': 0.1, 'l2': 0.2, 't1': 0.3, 'l3': 1.2, 'm1': 0.4}, 'amb': [['pen', 1560, 860, 300, 150, 'far']]})
shotdef('S04B', 15.30, {'layout': 'L-K10', 'fill': {
    'p1': None,
    'c1': {'ic': 'chip', 'data': {'name': '补天', 'en': 'BUTIAN SRC', 'sub': '漏洞响应平台', 'icon': 'shield-check', 'img': SH('logo_butian')}, 'tone': 'card'},
    'l1': lab('+', 72, 'num c'),
    'c2': {'ic': 'chip', 'data': {'name': '漏洞盒子', 'en': 'VULBOX', 'sub': '众测平台', 'icon': 'shield-check', 'img': SH('logo_vulbox')}, 'tone': 'card'},
    'l2': None, 'l3': None},
    'cue': {'c1': 0.6, 'l1': 1.2, 'c2': 1.5},
    'co': [{'from': [960, 800], 'to': [960, 900], 'label': '正规 SRC 平台', 'en': 'LEGIT PLATFORMS', 'hot': True}],
    'deco': [[160, 300, 'NEWBIE PICK · 新手优先']], 'amb': [['pen', 1620, 140, 240, 120, 'far']]})
shotdef('S05A', 19.55, {'layout': 'L-K29', 'fill': {'s1': None, 'c1': None},
    'sc': sc(R_LDHZ, WIN, remap=[[0, 6.6], [0.85, 6.6], [0.86, 11.0], [1.5, 11.0]],
             push=[{'at': -0.2, 'rect': [200, 140, 1240, 620], 'dur': 0.1}, {'at': 0.86, 'rect': [0, 120, 1920, 860], 'dur': 0.05}],
             ann=[{'type': 'mark', 'rect': [244, 306, 976, 50], 'at': 0.25, 'out': 0.85, 'label': '官网', 'side': 'below'}],
             mask=BROWSER)})
shotdef('S05B', 21.05, {'layout': 'L-K29', 'fill': {'s1': None, 'c1': None},
    'sc': sc(R_BT, WIN, enter=False, remap=[[0, 5.3], [0.85, 5.3], [0.86, 8.6], [1.5, 8.6]],
             push=[{'at': -0.2, 'rect': [200, 140, 1240, 620], 'dur': 0.1}, {'at': 0.86, 'rect': [0, 120, 1920, 860], 'dur': 0.05}],
             ann=[{'type': 'mark', 'rect': [244, 566, 794, 52], 'at': 0.2, 'out': 0.85, 'label': '官网', 'side': 'below'}],
             mask=BROWSER)})

# ③ 补天三区 + 审核 --------------------------------------------------------------
shotdef('S06', 22.55, {'layout': 'L-K29', 'fill': {
    's1': None,
    'c1': {'ic': 'stat', 'data': {'value': '6,666', 'unit': '家', 'label': '入驻企业', 'en': 'ENTERPRISES ON BUTIAN', 'icon': 'building-2'}, 'tone': 'card', 'rect': [1408, 300, 448, 520]}},
    'cue': {'c1': 3.4},
    'sc': sc(R_ZONE, [64, 104, 1312, 920], narrow=True, remap=[[0, 13.6], [5.45, 13.6]],
             push=[{'at': 1.0, 'rect': [440, 860, 2200, 300], 'dur': 0.9}],
             ann=[{'type': 'mark', 'rect': [466, 914, 520, 186], 'at': 3.4}],
             mask=BT_TOP)})
shotdef('S07A', 28.00, {'layout': 'L-K29', 'fill': {'s1': None, 'c1': None},
    'sc': sc(R_ZONE, WIN, remap=[[0, 13.6], [5.0, 13.6]],
             push=[{'at': 2.4, 'rect': [380, 1090, 2320, 678], 'dur': 0.9}],
             ann=[{'type': 'mark', 'rect': [912, 88, 136, 70], 'at': 1.2, 'out': 2.3, 'label': '项目大厅', 'side': 'below'},
                  {'type': 'mark', 'rect': [455, 1200, 740, 115], 'at': 3.3, 'label': '三个区域', 'side': 'below'}],
             mask=BT_TOP)})
ZONES = ['企业 SRC', '专属 SRC', '公益 SRC']
ZICON = ['building-2', 'award', 'users']
def zone_tags(cur, shown):
    return {f'l{i + 1}': (tag(z, 'hot' if i == cur else 'card', icon=ZICON[i], rect=TAG_ROW[i]) if i in shown else None) for i, z in enumerate(ZONES)}
shotdef('S07B', 33.00, {'layout': 'L-N12A', 'fill': dict(zone_tags(1, [0, 1]), l1=tag('企业 SRC', 'card', icon='building-2', rect=TAG_ROW[0]), p1=None, l4=None, l5=None, l6=None),
    'cue': {'l1': 0.0, 'l2': 1.24},
    'sc': sc(R_ZONE, WIN_T, remap=[[0, 0.3], [1.2, 0.3], [1.21, 4.8], [2.4, 4.8]],
             push=[{'at': -0.2, 'rect': [380, 1180, 2320, 588], 'dur': 0.1}, {'at': 1.21, 'rect': [380, 660, 2320, 966], 'dur': 0.05}],
             mask=BT_TOP + QAX_LOGO + ZS_LOGOS)})
shotdef('S07C', 35.40, {'layout': 'L-N12A', 'fill': dict(zone_tags(2, [0, 1, 2]), p1=None, l4=None, l5=None, l6=None),
    'cue': {'l1': OLD, 'l2': OLD, 'l3': 0.0},
    'sc': sc(R_ZONE, WIN_T, enter=False, remap=[[0, 9.8], [1.2, 9.8]],
             push=[{'at': -0.2, 'rect': [380, 660, 2320, 966], 'dur': 0.1}],
             mask=BT_TOP)})
shotdef('S08', 36.60, {'layout': 'L-N17', 'scene': 'B', 'fill': {
    't1': title('不管哪个区\n都要过审核', 104),
    'c1': {'ic': 'step', 'data': {'idx': '01', 'name': '提交', 'en': 'SUBMIT', 'icon': 'bug'}},
    'c2': {'ic': 'step', 'data': {'idx': '02', 'name': '初审', 'en': '1ST REVIEW', 'img': G('magnifier')}},
    'c3': {'ic': 'keyword', 'data': {'word': '判定', 'en': 'PASS OR NOT', 'exp': '审核通过了吗？', 'icon': 'badge-check'}},
    'm1': img('stamp', [1080, 352, 200, 210]),
    'l1': tag('通过 → 发奖', icon='coins', rect=[1312, 344, 544, 88]),
    'l2': tag('不通过 → 不发', icon='circle-x', rect=[1312, 448, 544, 96]),
    'l3': tag('企业 SRC + 复审', 'hot', icon='building-2', rect=[1312, 552, 544, 96]),
    'l4': img('envelope', [1560, 680, 296, 220]), 'l5': None},
    'cue': {'t1': 0.1, 'c1': 0.25, 'c2': 3.4, 'c3': 4.4, 'm1': 4.6, 'l1': 6.3, 'l4': 6.5, 'l2': 7.0, 'l3': 8.1},
    'lines': [[1248, 556, 1312, 388], [1248, 556, 1312, 496], [1248, 556, 1312, 600, 1], [400, 728, 432, 640], [768, 640, 800, 556]],
    'deco': [[64, 344, 'SUBMIT → REVIEW → PASS → PAY']]})

# ④ 三区区别 ------------------------------------------------------------------
shotdef('S09', 47.20, {'layout': 'L-N13', 'fill': {
    'p1': img('three_doors', [560, 240, 800, 784], DIECUT),
    'c1': tag('三个区，差在哪？', dot=True),
    'm1': None,
    'l1': lab('周期<small>DURATION</small>', 88), 'l2': lab('竞争<small>COMPETITION</small>', 88), 'l3': lab('资产范围<small>SCOPE</small>', 88),
    'l4': lab('难度<small>DIFFICULTY</small>', 88), 'l5': lab('{{适合谁}}<small>WHO IT FITS</small>', 88)},
    'cue': {'p1': 0.2, 'c1': 0.4, 'l1': 1.0, 'l2': 1.2, 'l3': 1.4, 'l4': 1.6, 'l5': 1.9},
    'bokeh': [[1700, 900, 100], [220, 200, 90]]})
STAIR = [[800, 128, 1056, 240], [704, 400, 1152, 240], [608, 672, 1248, 240]]   # 难度台阶：专属在上、企业在中、公益在下
TIER = [  # 档名、英文、说明、数值、贴纸
    ('专属 SRC', 'EXCLUSIVE · 冲榜', '几天到十几天 · 竞争大', '有实战', 'sprint'),
    ('企业 SRC', 'ENTERPRISE · 深耕', '长期开放 · 资产广', '有基础', 'deep_farm'),
    ('公益 SRC', 'PUBLIC · 练手', '门槛最低 · 审核宽松', '零基础', 'practice_wall')]
def tiers(cur, filled):
    out = {}
    for i, (lv, en, desc, val, im) in enumerate(TIER):
        d = {'level': lv, 'en': en, 'band': 'hot' if i == cur else 'card'}
        if i in filled: d.update(desc=desc, value=val, img=G(im))
        out[f'c{i + 1}'] = {'ic': 'tier', 'data': d, 'tone': 'hot' if i == cur else 'lit', 'rect': STAIR[i]}
    return out
STAIR_T = title('三个区\n难度台阶', 104, [64, 232, 512, 288], kicker='3 ZONES · 3 LEVELS')
shotdef('S10', 50.05, {'layout': 'L-K01', 'scene': 'B', 'fill': dict(tiers(0, [0]), t1=STAIR_T, l1=lab('难度 ↑<small>LEVEL</small>', 52, 'dim', [64, 616, 512, 120]), c4=None, m1=None, m2=None, m3=None, m4=None),
    'cue': {'t1': 0.1, 'c3': 0.3, 'c2': 0.42, 'c1': 0.6, 'l1': 1.0},
    'deco': [[64, 176, 'ZONE 01 · 专属 SRC']]})
shotdef('S11', 60.15, {'layout': 'L-K01', 'scene': 'B', 'fill': dict(tiers(1, [0, 1]), t1=STAIR_T, l1=lab('难度 ↑<small>LEVEL</small>', 52, 'dim', [64, 616, 512, 120]), c4=None, m1=None, m2=None, m3=None, m4=None),
    'cue': {'t1': OLD, 'c3': OLD, 'c1': OLD, 'l1': OLD, 'c2': 0.2},
    'deco': [[64, 176, 'ZONE 02 · 企业 SRC']]})
shotdef('S12', 67.05, {'layout': 'L-K01', 'scene': 'B', 'fill': dict(tiers(2, [0, 1, 2]), t1=STAIR_T, l1=lab('从这里起步<small>START HERE ↑</small>', 56, '', [64, 616, 512, 120]), c4=None, m1=None, m2=None, m3=None, m4=None),
    'cue': {'t1': OLD, 'c1': OLD, 'c2': OLD, 'c3': 0.2, 'l1': 6.0},
    'deco': [[64, 176, 'ZONE 03 · 公益 SRC']], 'lines': [[576, 676, 608, 792, 1]]})

# ⑤ 避坑 ----------------------------------------------------------------------
shotdef('S13', 75.75, {'layout': 'L-K23', 'fill': {
    'p1': img('vault_week', [64, 104, 640, 768], DIECUT),
    't1': title('误区 ① 直接冲专属', 104),
    'c1': tag('盯着专属 SRC · 想冲高额赏金', icon='target'),
    'c2': {'ic': 'stat', 'data': {'value': '7', 'unit': '天', 'label': '连漏洞突破口都没找到', 'en': 'ZERO FOOTHOLD', 'icon': 'clock'}, 'tone': 'card'},
    'l1': tag('白白浪费时间', 'hot', icon='hourglass')},
    'cue': {'t1': 0.1, 'p1': 0.4, 'c1': 3.0, 'c2': 6.7, 'l1': 9.6},
    'deco': [[740, 896, 'MYTH 01 · 重点提醒 · EXCLUSIVE ≠ BEGINNER']], 'bokeh': [[300, 960, 90]]})
shotdef('S14', 86.50, {'layout': 'L-N11', 'fill': {
    'p1': img('skip_basics', [64, 104, 1056, 920], DIECUT),
    'c1': {'ic': 'keyword', 'data': {'word': '看不上公益', 'en': 'MYTH 02', 'exp': '觉得没含金量', 'icon': 'triangle-alert'}, 'tone': 'card', 'rect': [1184, 208, 672, 248]},
    'm1': None,
    'c2': {'ic': 'verdict', 'data': {'text': '大错特错', 'en': 'VERDICT', 'mark': '✗'}, 'tone': 'hot'},
    'l1': tag('没含金量', 'card', rect=[1184, 800, 320, 80]), 'l2': tag('挖了没意义', 'card', rect=[1520, 800, 336, 80])},
    'cue': {'p1': 0.2, 'c1': 0.4, 'l1': 1.3, 'l2': 2.8, 'c2': 4.6},
    'bokeh': [[1700, 960, 90]]})
shotdef('S15', 92.20, {'layout': 'L-N08', 'fill': {
    't1': title('基础\n打不牢？', 104, [64, 168, 480, 288], kicker='FOUNDATION'),
    'm1': {'ic': 'layers', 'data': {'layers': [
        {'name': '专属 SRC', 'en': 'EXCLUSIVE', 'icon': 'award', 'desc': '挖不出漏洞'},
        {'name': '企业 SRC', 'en': 'ENTERPRISE', 'icon': 'building-2', 'desc': '挖不出漏洞'},
        {'name': '公益 SRC', 'en': 'PUBLIC · 地基', 'icon': 'users', 'hit': True, 'desc': '先把基础打牢'}]}, 'rect': [576, 104, 1280, 920]},
    'l1': img('block_tower', [64, 480, 480, 540], DIECUT), 'l2': None, 'l3': None},
    'cue': {'t1': 0.1, 'm1': 0.3, 'l1': 1.0}})
shotdef('S16', 97.35, {'layout': 'L-K14', 'fill': {
    's1': img('skip_leap', [1400, 660, 456, 364], DIECUT),
    'l1': lab('零基础<small>→ 公益 SRC</small>', 120, 'c'),
    'l2': lab('有基础<small>→ 企业 SRC</small>', 120, 'c'),
    'l3': lab('有实战<small>→ 专属 SRC</small>', 120, 'c')},
    'cue': {'l1': 2.3, 'l2': 2.7, 'l3': 3.1, 's1': 4.4},
    'lines': [[632, 508, 688, 508, 0], [1224, 508, 1280, 508, 0]],
    'co': [{'from': [368, 660], 'to': [900, 820], 'label': '跳级硬刚 = 得不偿失', 'en': 'DON’T SKIP LEVELS', 'hot': True}],
    'deco': [[96, 200, 'MATCH YOUR LEVEL · 选匹配自己水平的区']]})

# ⑥ 收尾 ----------------------------------------------------------------------
shotdef('S17A', 104.45, {'layout': 'L-K29', 'fill': {'s1': None, 'c1': None},
    'sc': sc(R_RULE, WIN, remap=[[0, 11.0], [3.3, 11.0]],
             push=[{'at': 0.5, 'rect': [1040, 660, 1500, 520], 'dur': 0.9}],
             ann=[{'type': 'mark', 'rect': [1110, 795, 1050, 62], 'at': 1.8, 'label': '奖励机制', 'side': 'below'}],
             mask=RULE_LINKS)})
shotdef('S17B', 107.75, {'layout': 'L-K13', 'fill': {
    'l1': lab('回报不错，但前提是', 104, 'c dim', [240, 104, 1440, 168]), 'k1': None,
    'l2': lab('摸透[[规则]]<small>KNOW THE RULES</small>', 360, 'disp c')},
    'cue': {'l1': 0.1, 'l2': 0.6},
    'bokeh': [[300, 820, 130], [1650, 300, 110]], 'lines': [[240, 296, 1680, 296, 1]],
    'deco': [[64, 128, 'GOLDEN RULE · 金句']], 'amb': [['clips', 88, 820, 240, 200, 'far']]})
shotdef('S18', 110.60, {'layout': 'L-N10', 'fill': {
    't1': title('踏实积累\n收获自来', 104, [64, 232, 560, 288], bar=True, kicker='KEEP GOING'),
    'm1': img('coin_sprout', [760, 104, 900, 900]),
    'l1': tag('选对平台', 'lit', icon='check', rect=[64, 600, 440, 96]),
    'l2': tag('摸透规则', 'lit', icon='check', rect=[64, 728, 440, 96]),
    'l3': tag('找不到方向？不用慌', 'card', icon='flag', rect=[1176, 880, 680, 96])},
    'cue': {'l1': 0.3, 'l2': 0.6, 'l3': 1.7, 't1': 2.7, 'm1': 0.2},
    'deco': [[64, 176, 'ROUND UP · 两件事做对']], 'bokeh': [[1760, 220, 110], [160, 980, 80]]})

shots = []
for i, (sid, t0, spec) in enumerate(S):
    t1 = S[i + 1][1] if i + 1 < len(S) else TOTAL
    sp = dict(spec, id=sid, dur=round(t1 - t0, 3), ambBase=AMB)
    sp['t0'] = t0
    shots.append(sp)
assert abs(sum(s['dur'] for s in shots) - TOTAL) < 1e-6
json.dump({'id': 'BM02', 'prefix': 'BM02', 'title': 'SRC 平台怎么发钱：补天三个区域怎么选',
           'note': '镜头表由 make_episode.py 生成，不要手改。t0 = 镜头在成片里的起点（秒）。',
           'voice': 'footage/src/图片和附件/bw02.mp3', 'shots': shots},
          open(os.path.join(EP, 'episode.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(shots), '个镜头，总长', round(sum(s['dur'] for s in shots), 3), 's')
