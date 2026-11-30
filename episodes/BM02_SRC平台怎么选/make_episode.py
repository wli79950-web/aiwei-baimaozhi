#!/usr/bin/env python3
"""BM02 镜头表生成器（竖屏 1080×1920，2026-11-30 用户确认整期改竖屏）：按《剪辑思路.md》把每个镜头写成 engine/shot.js 的镜头描述 → episode.json。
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
BROWSER = [[112, 66, 1480, 48], [1808, 66, 56, 46], [0, 1006, 1920, 74],          # 地址栏 + 搜索框热搜、头像、任务栏
           [1430, 220, 490, 786], [1760, 150, 152, 62]]                             # 百度右栏（热搜新闻）、账号「156***」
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

# ---- 竖屏 1080×1920（视觉系统 1.10）：只用 cards_v/ 竖屏排版；平台界面区（y ≥ 1540、右侧 x ≥ 952 且 y 880–1540）不放字 ----
WIN = [64, 368, 952, 600]            # 录屏窗口（L-V05 的 s1）：画面宽 88%
BOKEH = [[900, 300, 110], [160, 1440, 90]]

S = []
def shotdef(sid, t0, spec): S.append((sid, t0, spec))

# ① 开场钩子 ------------------------------------------------------------------
shotdef('S01', 0.0, {'layout': 'L-V01', 'fill': {
    't1': title('先搞懂\n平台怎么发钱', 120, bar=True),
    'k1': lab('HOW SRC PAYS · 最快的捷径', 22, 'mic'),
    'm1': img('bounty_coins', [114, 500, 852, 852]),
    'c1': tag('提交 → 审核 → 发奖', icon='coins', rect=[64, 1240, 720, 104])},
    'cue': {'t1': 0.1, 'k1': 0.2, 'm1': 0.4, 'c1': 2.2},
    'bokeh': BOKEH})
shotdef('S02', 4.10, {'layout': 'L-V07', 'fill': {
    't1': title('80% 的新手\n白忙一场', 112),
    'm1': img('phone_ignored', [296, 300, 720, 820]),
    'c1': {'ic': 'shot', 'data': {'img': SH('notice_ignored'), 'title': '补天 · 漏洞状态通知', 'mark': [0.24, 0.732, 0.13, 0.135]}, 'rect': [64, 936, 760, 440]}},
    'cue': {'t1': 0.15, 'm1': 0.5, 'c1': 1.9},
    'deco': [[64, 300, 'STATUS · IGNORED · 交了，没拿到']], 'amb': [['paper', 700, 1300, 360, 320, 'near']]})
shotdef('S03', 8.80, {'layout': 'L-VK10', 'fill': {
    'p1': title('根本原因\n就两个', 120, [64, 96, 952, 352], kicker='ROOT CAUSE'),
    'c1': {'ic': 'chip', 'data': {'name': '没选对平台', 'en': 'CAUSE 01 · PLATFORM', 'sub': '去哪儿交', 'icon': 'flag', 'img': G('signpost')}, 'tone': 'card'},
    'l1': lab('+', 72, 'num c'),
    'c2': {'ic': 'chip', 'data': {'name': '没摸透规则', 'en': 'CAUSE 02 · RULES', 'sub': '怎么才算数', 'icon': 'file-text', 'img': G('rulebook')}, 'tone': 'hot'},
    'l2': None, 'l3': None},
    'cue': {'p1': 0.1, 'c1': 1.75, 'l1': 2.6, 'c2': 2.9},
    'bokeh': BOKEH, 'amb': [['clips', 720, 1330, 280, 240, 'far']]})

# ② 选平台 --------------------------------------------------------------------
shotdef('S04A', 13.30, {'layout': 'L-VN15', 'fill': {
    'l1': tag('先解决原因 ①', 'aux', icon='flag'),
    'l2': lab('没选对平台 → 选对', 52, 'dim'),
    't1': title('选{{平台}}', 192, bar=True),
    'k1': lab('STEP 01 · PICK A PLATFORM', 22, 'mic'),
    'l3': lab('新手优先：正规 SRC 平台', 54, ''),
    'm1': img('signpost')},
    'cue': {'l1': 0.1, 'l2': 0.2, 'm1': 0.3, 't1': 0.4, 'k1': 0.5, 'l3': 1.2},
    'bokeh': BOKEH, 'amb': [['pen', 680, 1340, 320, 160, 'far']]})
shotdef('S04B', 15.30, {'layout': 'L-VK10', 'fill': {
    'p1': title('新手优先选\n[[正规]] SRC 平台', 104, [64, 96, 952, 352], kicker='NEWBIE PICK'),
    'c1': {'ic': 'chip', 'data': {'name': '补天', 'en': 'BUTIAN SRC', 'sub': '漏洞响应平台', 'icon': 'shield-check', 'img': SH('logo_butian')}, 'tone': 'card'},
    'l1': lab('+', 72, 'num c'),
    'c2': {'ic': 'chip', 'data': {'name': '漏洞盒子', 'en': 'VULBOX', 'sub': '众测平台', 'icon': 'shield-check', 'img': SH('logo_vulbox')}, 'tone': 'card'},
    'l2': None, 'l3': None},
    'cue': {'p1': 0.1, 'c1': 0.6, 'l1': 1.2, 'c2': 1.5},
    'bokeh': BOKEH, 'amb': [['pen', 700, 1340, 300, 150, 'far']]})
SEARCH_T = title('浏览器搜官网\n就能找到入口', 112)
shotdef('S05A', 19.55, {'layout': 'L-V05', 'fill': {
    't1': SEARCH_T, 'k1': lab('SEARCH · 官网入口', 22, 'mic'), 's1': None,
    'c1': {'ic': 'keyword', 'data': {'word': '漏洞盒子', 'en': 'VULBOX', 'exp': '搜到的第一条就是官网', 'icon': 'search'}, 'tone': 'card'}},
    'cue': {'t1': 0.1, 'k1': 0.15, 'c1': 0.3},
    'sc': sc(R_LDHZ, WIN, remap=[[0, 6.6], [0.85, 6.6], [0.86, 11.0], [1.75, 11.0]],
             push=[{'at': 0, 'rect': [200, 140, 1240, 620], 'dur': 0.02}, {'at': 0.86, 'rect': [0, 120, 1400, 780], 'dur': 0.02}],
             ann=[{'type': 'mark', 'rect': [244, 306, 976, 50], 'at': 0.25, 'out': 0.85}],
             mask=BROWSER)})
shotdef('S05B', 21.30, {'layout': 'L-V05', 'fill': {
    't1': title('补天也一样\n认准官网', 112), 'k1': lab('SEARCH · 补天官网', 22, 'mic'), 's1': None,
    'c1': {'ic': 'keyword', 'data': {'word': '补天', 'en': 'BUTIAN', 'exp': '认准「漏洞响应平台」', 'icon': 'search'}, 'tone': 'card'}},
    'cue': {'t1': 0.0, 'k1': 0.05, 'c1': 0.1},
    'sc': sc(R_BT, WIN, enter=False, remap=[[0, 5.3], [0.6, 5.3], [0.61, 8.6], [1.25, 8.6]],
             push=[{'at': 0, 'rect': [200, 140, 1240, 620], 'dur': 0.02}, {'at': 0.61, 'rect': [0, 120, 1400, 780], 'dur': 0.02}],
             ann=[{'type': 'mark', 'rect': [244, 566, 794, 52], 'at': 0.1, 'out': 0.6}],
             mask=BROWSER)})

# ③ 补天三区 + 审核 --------------------------------------------------------------
shotdef('S06', 22.55, {'layout': 'L-V05', 'fill': {
    't1': title('补天：大厂、中小企业\n成百上千', 104), 'k1': lab('BUTIAN · 项目大厅', 22, 'mic'), 's1': None,
    'c1': {'ic': 'stat', 'data': {'value': '6,666', 'unit': '家', 'label': '入驻企业', 'en': 'ENTERPRISES ON BUTIAN', 'icon': 'building-2'}, 'tone': 'card'}},
    'cue': {'t1': 0.1, 'k1': 0.2, 'c1': 3.5},
    'sc': sc(R_ZONE, WIN, remap=[[0, 13.6], [5.45, 13.6]],
             push=[{'at': 1.0, 'rect': [440, 860, 2200, 300], 'dur': 0.9}],
             ann=[{'type': 'mark', 'rect': [466, 914, 520, 186], 'at': 3.4}],
             mask=BT_TOP)})
shotdef('S07A', 28.00, {'layout': 'L-V05', 'fill': {
    't1': title('项目大厅\n往下滑', 112), 'k1': lab('HALL · 往下滑', 22, 'mic'), 's1': None,
    'c1': {'ic': 'keyword', 'data': {'word': '三个区域', 'en': '3 ZONES', 'exp': '企业 · 专属 · 公益', 'icon': 'layers'}, 'tone': 'card'}},
    'cue': {'t1': 0.1, 'k1': 0.2, 'c1': 3.3},
    'sc': sc(R_ZONE, WIN, remap=[[0, 13.6], [5.0, 13.6]],
             push=[{'at': 2.4, 'rect': [380, 1090, 2320, 678], 'dur': 0.9}],
             ann=[{'type': 'mark', 'rect': [912, 88, 136, 70], 'at': 1.2, 'out': 2.3, 'label': '项目大厅', 'side': 'below'},
                  {'type': 'mark', 'rect': [455, 1200, 740, 115], 'at': 3.3}],
             mask=BT_TOP)})
ZONES = ['企业 SRC', '专属 SRC', '公益 SRC']
def zone_list(cur):
    return {'ic': 'list', 'data': {'items': [{'text': z, 'state': 'now'} if i == cur else ({'text': z, 'state': 'done'} if i < cur else z) for i, z in enumerate(ZONES)]}, 'tone': 'card'}
shotdef('S07B', 33.00, {'layout': 'L-V05', 'fill': {'t1': title('① 企业 SRC', 120), 'k1': lab('ZONE 1 / 3 · ENTERPRISE', 22, 'mic'), 's1': None, 'c1': zone_list(0)},
    'cue': {'t1': 0.05, 'k1': 0.1, 'c1': 0.1},
    'sc': sc(R_ZONE, WIN, enter=False, remap=[[0, 0.3], [1.24, 0.3]],
             push=[{'at': 0, 'rect': [380, 1150, 2320, 618], 'dur': 0.02}], mask=BT_TOP + QAX_LOGO)})
shotdef('S07C', 34.24, {'layout': 'L-V05', 'fill': {'t1': title('② 专属 SRC', 120), 'k1': lab('ZONE 2 / 3 · EXCLUSIVE', 22, 'mic'), 's1': None, 'c1': zone_list(1)},
    'cue': {'t1': 0.0, 'k1': 0.05, 'c1': 0.1},
    'sc': sc(R_ZONE, WIN, enter=False, remap=[[0, 4.8], [1.16, 4.8]],
             push=[{'at': 0, 'rect': [380, 640, 2320, 1000], 'dur': 0.02}], mask=BT_TOP + ZS_LOGOS)})
shotdef('S07D', 35.40, {'layout': 'L-V05', 'fill': {'t1': title('③ 公益 SRC', 120), 'k1': lab('ZONE 3 / 3 · PUBLIC', 22, 'mic'), 's1': None, 'c1': zone_list(2)},
    'cue': {'t1': 0.0, 'k1': 0.05, 'c1': 0.1},
    'sc': sc(R_ZONE, WIN, enter=False, remap=[[0, 9.8], [1.2, 9.8]],
             push=[{'at': 0, 'rect': [380, 640, 2320, 1000], 'dur': 0.02}], mask=BT_TOP)})
shotdef('S08', 36.60, {'layout': 'L-VN17', 'scene': 'B', 'fill': {
    't1': title('不管哪个区\n都要过审核', 104),
    'c1': {'ic': 'step', 'data': {'idx': '01', 'name': '提交', 'en': 'SUBMIT', 'icon': 'bug'}},
    'c2': {'ic': 'step', 'data': {'idx': '02', 'name': '初审', 'en': '1ST REVIEW', 'img': G('magnifier')}},
    'c3': {'ic': 'keyword', 'data': {'word': '判定', 'en': 'PASS OR NOT', 'exp': '通过了吗？', 'img': G('stamp')}},
    'm1': None,
    'l1': tag('通过就发奖', icon='coins'),
    'l2': tag('不过不发', icon='circle-x'),
    'l3': tag('企业要复审', 'hot', icon='building-2'),
    'l4': img('envelope', [600, 1168, 300, 208]), 'l5': None},
    'cue': {'t1': 0.1, 'c1': 0.25, 'c2': 3.4, 'c3': 4.4, 'l1': 6.3, 'l4': 6.5, 'l2': 7.0, 'l3': 8.1},
    'lines': [[264, 568, 264, 600], [264, 840, 264, 872], [512, 1072, 560, 924], [512, 1072, 560, 1020], [512, 1072, 560, 1116, 1]],
    'deco': [[528, 360, 'SUBMIT → REVIEW → PASS → PAY']]})

# ④ 三区区别 ------------------------------------------------------------------
shotdef('S09', 47.20, {'layout': 'L-VN13', 'fill': {
    'p1': img('three_doors', [470, 560, 546, 700], DIECUT),
    'c1': tag('三个区，差在哪？', dot=True),
    'm1': None,
    'l1': lab('周期<small>DURATION</small>', 88), 'l2': lab('竞争<small>COMPETITION</small>', 88), 'l3': lab('资产范围<small>SCOPE</small>', 88),
    'l4': lab('难度<small>DIFFICULTY</small>', 88), 'l5': lab('{{适合谁}}<small>WHO IT FITS</small>', 88)},
    'cue': {'c1': 0.1, 'p1': 0.3, 'l1': 1.0, 'l2': 1.2, 'l3': 1.4, 'l4': 1.6, 'l5': 1.9},
    'bokeh': BOKEH})
STAIR = [[144, 472, 872, 216], [104, 700, 848, 216], [64, 928, 872, 216]]   # 难度台阶：专属在上、企业在中、公益在下（右沿避开按钮列）
TIER = [  # 档名、英文、说明、数值、贴纸
    ('专属 SRC', 'EXCLUSIVE', '几天到十几天', '有实战', 'sprint'),
    ('企业 SRC', 'ENTERPRISE', '长期开放', '有基础', 'deep_farm'),
    ('公益 SRC', 'PUBLIC', '门槛最低', '零基础', 'practice_wall')]
def tiers(cur, filled):
    out = {}
    for i, (lv, en, desc, val, im) in enumerate(TIER):
        d = {'level': lv, 'en': en, 'band': 'hot' if i == cur else 'card'}
        if i in filled: d.update(desc=desc, value=val, img=G(im))
        out[f'c{i + 1}'] = {'ic': 'tier', 'data': d, 'tone': 'hot' if i == cur else 'lit', 'rect': STAIR[i]}
    return out
STAIR_T = title('三个区\n难度台阶', 104)
EMPTY = dict(c4=None, m1=None, m2=None, m3=None, m4=None)
shotdef('S10', 50.05, {'layout': 'L-VK01', 'scene': 'B', 'fill': dict(tiers(2, [0, 1, 2]), t1=STAIR_T, l1=lab('从最下面一级起步<small>START HERE ↑</small>', 56), **EMPTY),
    'cue': {'t1': 0.1, 'c1': 0.4, 'c2': 10.3, 'c3': 17.2, 'l1': 24.3},   # 专属 50.26 · 企业 60.37 · 公益 67.27 · 练手 74.5
    'deco': [[64, 1180, 'EXCLUSIVE · ENTERPRISE · PUBLIC']]})

# ⑤ 避坑 ----------------------------------------------------------------------
shotdef('S13', 75.75, {'layout': 'L-VK23', 'fill': {
    'p1': img('vault_week', None, DIECUT),
    't1': title('误区 ① 直接冲专属', 104),
    'c1': tag('盯着专属 · 想冲高额赏金', icon='target'),
    'c2': {'ic': 'stat', 'data': {'value': '7', 'unit': '天', 'label': '连漏洞突破口都没找到', 'en': 'ZERO FOOTHOLD', 'icon': 'clock'}, 'tone': 'card'},
    'l1': tag('白白浪费时间', 'hot', icon='hourglass')},
    'cue': {'t1': 0.1, 'p1': 0.4, 'c1': 3.0, 'c2': 6.7, 'l1': 9.6},
    'deco': [[64, 1390, 'MYTH 01 · 重点提醒']], 'bokeh': BOKEH})
shotdef('S14', 86.50, {'layout': 'L-VN11', 'fill': {
    'p1': img('skip_basics', None, DIECUT),
    'c1': {'ic': 'keyword', 'data': {'word': '看不上公益', 'en': 'MYTH 02', 'exp': '觉得没含金量', 'icon': 'triangle-alert'}, 'tone': 'card'},
    'm1': None,
    'c2': {'ic': 'verdict', 'data': {'text': '大错特错', 'en': 'VERDICT', 'mark': '!'}, 'tone': 'hot'},
    'l1': tag('没含金量', 'card'), 'l2': tag('挖了没意义', 'card')},
    'cue': {'p1': 0.2, 'c1': 0.4, 'l1': 1.3, 'l2': 2.8, 'c2': 4.6},
    'bokeh': BOKEH})
shotdef('S15', 92.20, {'layout': 'L-VN08', 'fill': {
    't1': title('基础\n打不牢？', 104),
    'm1': {'ic': 'layers', 'data': {'layers': [
        {'name': '专属 SRC', 'en': 'EXCLUSIVE', 'icon': 'award', 'desc': '挖不出漏洞'},
        {'name': '企业 SRC', 'en': 'ENTERPRISE', 'icon': 'building-2', 'desc': '挖不出漏洞'},
        {'name': '公益 SRC', 'en': 'PUBLIC · 地基', 'icon': 'users', 'hit': True, 'desc': '先打牢基础'}]}, 'rect': [64, 312, 888, 760]},
    'l1': img('block_tower', [560, 1060, 456, 420], DIECUT), 'l2': None, 'l3': None},
    'cue': {'t1': 0.1, 'm1': 0.3, 'l1': 1.0}})
shotdef('S16', 97.35, {'layout': 'L-VK14', 'fill': {
    's1': img('skip_leap', [620, 1130, 396, 360], DIECUT),
    'l1': lab('零基础<small>→ 公益 SRC</small>', 140, 'c'),
    'l2': lab('有基础<small>→ 企业 SRC</small>', 140, 'c'),
    'l3': lab('有实战<small>→ 专属 SRC</small>', 140, 'c')},
    'cue': {'l1': 2.3, 'l2': 2.7, 'l3': 3.1, 's1': 4.4},
    'co': [{'from': [540, 1220], 'to': [330, 1300], 'label': '跳级硬刚 = 得不偿失', 'en': 'DON’T SKIP LEVELS', 'hot': True}],
    'deco': [[96, 200, 'MATCH YOUR LEVEL · 选匹配自己水平的区']], 'bokeh': BOKEH})

# ⑥ 收尾 ----------------------------------------------------------------------
shotdef('S17A', 104.45, {'layout': 'L-V05', 'fill': {
    't1': title('回报还不错', 112), 'k1': lab('BUTIAN · 奖励机制', 22, 'mic'), 's1': None,
    'c1': {'ic': 'keyword', 'data': {'word': '奖励机制', 'en': 'REWARDS', 'exp': '现金 · 荣誉币 · 库币', 'icon': 'coins'}, 'tone': 'card'}},
    'cue': {'t1': 0.1, 'k1': 0.2, 'c1': 1.8},
    'sc': sc(R_RULE, WIN, remap=[[0, 11.0], [3.3, 11.0]],
             push=[{'at': 0.5, 'rect': [1040, 660, 1500, 520], 'dur': 0.9}],
             ann=[{'type': 'mark', 'rect': [1110, 795, 1050, 62], 'at': 1.8}],
             mask=RULE_LINKS)})
shotdef('S17B', 107.75, {'layout': 'L-V08', 'fill': {
    'l1': lab('回报不错，但前提是', 96, 'c dim'), 'k1': None,
    'l2': lab('摸透\n[[规则]]<small>KNOW THE RULES</small>', 320, 'disp c wrap')},
    'cue': {'l1': 0.1, 'l2': 0.6},
    'lines': [[160, 368, 920, 368, 1]], 'deco': [[64, 96, 'GOLDEN RULE · 金句']],
    'bokeh': [[880, 1300, 130], [160, 500, 100]], 'amb': [['clips', 700, 1400, 300, 240, 'far']]})
shotdef('S18', 110.60, {'layout': 'L-V02', 'fill': {
    't1': title('踏实积累\n收获自来', 112), 'k1': lab('KEEP GOING · 两件事做对', 22, 'mic'),
    'm1': img('coin_sprout'),
    'l1': tag('选对平台', 'lit', icon='check'),
    'l2': tag('摸透规则', 'lit', icon='check'),
    'l3': tag('找不到方向？不用慌', 'card', icon='flag', rect=[64, 1240, 760, 110])},
    'cue': {'t1': 2.7, 'k1': 2.8, 'm1': 0.2, 'l1': 0.3, 'l2': 0.6, 'l3': 1.7},
    'lines': [[300, 700, 264, 552], [700, 720, 752, 812]], 'bokeh': BOKEH})

shots = []
for i, (sid, t0, spec) in enumerate(S):
    t1 = S[i + 1][1] if i + 1 < len(S) else TOTAL
    sp = dict(spec, id=sid, dur=round(t1 - t0, 3), ambBase=AMB)
    sp['t0'] = t0
    shots.append(sp)
assert abs(sum(s['dur'] for s in shots) - TOTAL) < 1e-6
json.dump({'id': 'BM02', 'prefix': 'BM02', 'title': 'SRC 平台怎么发钱：补天三个区域怎么选',
           'note': '镜头表由 make_episode.py 生成，不要手改。t0 = 镜头在成片里的起点（秒）。',
           'orientation': 'portrait', 'voice': 'footage/src/图片和附件/bw02.mp3', 'shots': shots},
          open(os.path.join(EP, 'episode.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(shots), '个镜头，总长', round(sum(s['dur'] for s in shots), 3), 's')
