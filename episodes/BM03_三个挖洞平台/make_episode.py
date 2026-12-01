#!/usr/bin/env python3
"""BM03 镜头表生成器：按《剪辑思路.md》把每个镜头写成 engine/shot.js 的镜头描述 → episode.json。
网页预览、分镜关键帧、AE 包（ae/build_ae.py）都读这一份。改镜头改这里，再重跑：
    python3 -I episodes/BM03_三个挖洞平台/make_episode.py
时间轴来自音频转写（footage/segs.json）；镜头 dur 由相邻切点相减，总长 = 口播 108.30s。
字幕不压进画面（用户在剪映里放），另出 SRT。"""
import json, os

EP = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(EP))
REL = os.path.relpath(EP, ROOT).replace('\\', '/')            # episodes/BM03_三个挖洞平台
G = lambda n: f'{REL}/assets/gen/bm03_{n}.png'               # 本期生图（抠图 / 调色 / 模切后）
SH = lambda n: f'{REL}/assets/shots/{n}.png'                  # 用户素材（已打码 / 裁切）
P = lambda n: f'{REL}/assets/photos/{n}.jpg'                  # 实拍静帧（已打码）
AMB = f'{REL}/assets/gen/bm03_'
TOTAL = 108.30
DIECUT = 'stk diecut'

REC = {  # 录屏原片：尺寸、帧数（30fps 帧序列 footage/frames/<名>/）、原片文件名
    '20261201_214159': (1920, 1062, 414, '录屏_20261201_214159.mp4'),          # 补天官网
    'report': (1920, 1148, 1579, '补天提交漏洞报告输入详细的漏洞描述、漏洞标题、图片-已加水印.mp4'),
    '20261201_202413': (1920, 1060, 272, '录屏_20261201_202413.mp4'),          # 漏洞盒子新手任务
    '20261201_215954': (1534, 1232, 438, '录屏_20261201_215954.mp4'),          # 漏洞盒子项目大厅
    '20261201_201216': (1920, 1060, 774, '录屏_20261201_201216.mp4'),          # 攻防世界
}
# 打码（原片像素 x, y, w, h）：见《打码清单.md》
BT_LOGOS = [[365, 566, 274, 100], [665, 566, 274, 100], [966, 566, 276, 100], [1268, 566, 274, 100],   # 专属 SRC 厂商 logo 第 1 排
            [365, 962, 274, 99], [665, 962, 274, 99], [966, 962, 276, 99], [1268, 962, 274, 99]]       # 第 2 排
REPORT_URL = [[1048, 722, 326, 34]]          # 详细细节第 1 行里的完整链接
VB_LOGOS = [[40, 380, 300, 852]]             # 项目大厅左侧 logo 列（萤石、PayPal、乐信……）

def sc(name, rect, remap=None, push=None, ann=None, mask=(), narrow=True):
    w, h, n, f = REC[name]
    base = {'rect': rect, 'enter': {'at': 0}, 'src': {'type': 'frames', 'url': f'footage/frames/{name}/%05d.jpg', 'fps': 30, 'count': n, 'w': w, 'h': h}}
    if narrow: base['narrow'] = True
    if remap: base['remap'] = remap
    if push: base['push'] = push
    if ann: base['ann'] = ann
    if mask: base['mask'] = [{'rect': list(r), 'mode': 'block'} for r in mask]
    return {'slot': 'sc', 'base': REL + '/', 'video': f'footage/src/图片和附件/{f}', 'spec': base}

def tag(text, tone='card', **k): return dict({'ic': 'tag', 'data': dict({'text': text}, **{a: b for a, b in k.items() if a in ('icon', 'en', 'dot')}), 'tone': tone}, **({'rect': k['rect']} if 'rect' in k else {}))
def lab(t, fs=52, cls='', rect=None): return dict({'t': t, 'fs': fs, 'cls': cls}, **({'rect': rect} if rect else {}))
def title(t, fs=104, rect=None, bar=False, kicker=None):
    d = {'title': t, 'fs': fs}
    if bar: d['bar'] = True
    if kicker: d['kicker'] = kicker
    return dict({'ic': 'title', 'data': d}, **({'rect': rect} if rect else {}))
def shot(img, ttl, tilt=0, rect=None, **k): return dict({'ic': 'shot', 'data': dict({'img': img, 'title': ttl}, **k)}, **({'tilt': tilt} if tilt else {}), **({'rect': rect} if rect else {}))
def img(n, rect=None, cls=None, **k): return dict({'img': n}, **({'rect': rect} if rect else {}), **({'cls': cls} if cls is not None else {}), **k)
WIN = [64, 104, 1306, 920]           # 和信息卡同框的录屏窗口：画面宽 68%（narrow）
CARD = lambda y=480, h=400: [1394, y, 462, h]   # 录屏右侧的信息卡（不压在窗口上）

S = []
def shotdef(sid, t0, spec): S.append((sid, t0, spec))

# ① 开场钩子 ------------------------------------------------------------------
shotdef('S01', 0.0, {'layout': 'L-K27', 'fill': {
    'p1': img(G('balance'), [1056, 140, 800, 760], DIECUT),
    't1': title('大学里最暴利的\n合法兼职？', 104, [64, 130, 960, 320], kicker='LEGAL SIDE JOB'),
    'c1': {'ic': 'formula', 'data': {'items': [{'t': '暴利', 'en': 'HIGH PAY', 'icon': 'coins'}, '+', {'t': '合法', 'en': 'LEGAL', 'icon': 'shield-check', 'hot': True}]}, 'rect': [64, 470, 960, 360]}},
    'cue': {'t1': 0.1, 'p1': 0.35, 'c1': 1.1},
    'bokeh': [[1720, 960, 110], [980, 180, 80]], 'deco': [[1080, 940, 'BALANCE · 暴利 = 合法'], [64, 860, 'Q · 什么兼职两头都占']]})
shotdef('S02', 3.6, {'layout': 'L-K10', 'fill': {
    'p1': None,
    'c1': {'ic': 'chip', 'data': {'name': '摇奶茶', 'en': 'BUBBLE TEA', 'sub': '时薪二十几', 'icon': 'x', 'img': G('shaker')}, 'tone': 'card'},
    'l1': lab('✕', 72, 'num c'),
    'c2': {'ic': 'chip', 'data': {'name': '送外卖', 'en': 'DELIVERY', 'sub': '风里来雨里去', 'icon': 'x', 'img': G('delivery_box')}, 'tone': 'card'},
    'l2': lab('~~不是它~~', 52, 'c'), 'l3': lab('~~也不是它~~', 52, 'c')},
    'cue': {'c1': 0.0, 'l2': 0.25, 'l1': 0.3, 'c2': 0.35, 'l3': 0.5},
    'deco': [[160, 340, 'NOT THIS · 01'], [1024, 340, 'NOT THIS · 02']], 'amb': [['earbuds', 1600, 130, 260, 200, 'far']]})
shotdef('S03', 5.7, {'layout': 'L-N19', 'fill': {
    'l1': img(G('dorm_desk'), [64, 150, 560, 560]),
    'm1': img(SH('agent_icon'), [700, 200, 520, 520], 'stk'),
    'l2': img(G('office_tower'), [1296, 130, 560, 600]),
    'l3': tag('在宿舍', 'lit', icon='laptop', rect=[64, 744, 400, 96]),
    'l4': tag('帮大企业找漏洞', 'hot', icon='bug', rect=[1296, 744, 560, 96]),
    'k1': lab('DORM → AGENT → ENTERPRISE', 20, 'mic', [712, 808, 496, 40])},
    'cue': {'m1': 0.1, 'k1': 0.3, 'l1': 0.8, 'l3': 0.9, 'l2': 1.1, 'l4': 1.35},
    'co': [{'from': [960, 230], 'to': [960, 150], 'label': 'AI 智能体', 'en': 'AI AGENT'}],
    'lines': [[600, 440, 700, 440, 'aux'], [1220, 440, 1300, 440, 1]],
    'deco': [[64, 128, 'SIDE JOB · 宿舍里就能做']]})
shotdef('S04', 9.0, {'layout': 'L-N07', 'fill': {
    'p1': None, 'm1': img(G('wall_crack'), [560, 112, 800, 700], DIECUT, pos='50% 50%'),
    'l1': lab('只要找到 {{1}} 个高危漏洞<small>ONE HIGH-RISK BUG IS ENOUGH</small>', 72, '', [224, 836, 1472, 132]), 'k1': None},
    'co': [{'from': [1010, 420], 'to': [1360, 300], 'label': '高危', 'en': 'HIGH RISK', 'hot': True}],
    'bokeh': [[260, 240, 120], [1680, 760, 110]], 'deco': [[128, 136, 'METAPHOR · 巨墙上的一道缝']]})
shotdef('S05', 11.55, {'layout': 'L-N04', 'fill': {
    'p1': img(G('phone_5000'), [690, 104, 560, 920]),
    'm1': shot(SH('bounty_2000'), '¥2,000 到账', -5, [64, 420, 560, 470]),
    'm2': shot(SH('bounty_4000'), '¥4,000 到账', 4, [1296, 380, 560, 520]),
    'm3': img(G('office_chair'), [120, 110, 300, 300])},
    'cue': {'m3': 0.1, 'p1': 1.1, 'm1': 2.0, 'm2': 2.2},
    'co': [{'from': [380, 200], 'to': [500, 150], 'label': '不用去上班', 'en': 'NO OFFICE'},
           {'from': [1240, 330], 'to': [1360, 200], 'label': '四位数起步', 'en': 'BOUNTY ¥1,000+', 'hot': True}],
    'deco': [[1296, 940, 'PAYOUT · 赏金到账']], 'amb': [['usb', 1680, 930, 180, 110, 'far']]})
shotdef('S06', 16.0, {'layout': 'L-K14', 'fill': {
    's1': img(G('treasure_chest'), [1560, 104, 300, 250]),
    'l1': {'ic': 'step', 'data': {'idx': '01', 'step': 3, 'name': '补天 SRC', 'en': 'BOUNTY', 'desc': '拿赏金', 'img': SH('logo_butian_plate')}, 'tone': 'card', 'rect': [64, 300, 560, 500]},
    'l2': {'ic': 'step', 'data': {'idx': '02', 'step': 3, 'name': '漏洞盒子', 'en': 'BEGINNER', 'desc': '新手入门', 'img': SH('logo_vulbox_plate')}, 'tone': 'card', 'rect': [680, 300, 560, 500]},
    'l3': {'ic': 'step', 'data': {'idx': '03', 'step': 3, 'name': '攻防世界', 'en': 'PRACTICE', 'desc': '练基本功', 'img': SH('logo_gfsj_plate')}, 'tone': 'hot', 'rect': [1296, 300, 560, 500]}},
    'cue': {'l1': 0.8, 'l2': 1.0, 'l3': 1.2, 's1': 2.9},
    'lines': [[624, 550, 680, 550, 0], [1240, 550, 1296, 550, 1]],
    'deco': [[64, 160, '3 PLATFORMS · 记住这三个'], [64, 864, 'BOUNTY / BEGINNER / PRACTICE · 搞钱宝地']],
    'amb': [['earbuds', 80, 880, 240, 150, 'far'], ['lanyard', 1720, 880, 160, 170, 'far']]})

# ② 补天 SRC --------------------------------------------------------------------
def chapter(n, name, en, plate, t1, l3, m1, amb):
    return {'layout': 'L-N15', 'fill': {
        'l1': tag(f'第 {n} 个 · 共 3 个', 'aux', icon='flag', rect=[64, 148, 580, 96]),
        'l2': img(SH(plate), [64, 268, 420, 112]),
        't1': title(t1, 176, [64, 400, 800, 248], bar=True),
        'k1': lab(f'PLATFORM 0{n} · {en}', 22, 'mic', [64, 672, 784, 36]),
        'l3': lab(l3, 54, '', [64, 744, 784, 88]),
        'm1': img(G(m1))}, 'amb': amb, 'deco': [[64, 112, f'0{n} / 03 · {name}']]}
shotdef('S07', 20.8, dict(chapter(1, '补天 SRC', 'BOUNTY PLATFORM', 'logo_butian_plate', '{{补天}} SRC', '正规 · 靠谱的漏洞悬赏平台', 'shield_badge',
                                  [['ruler', 1600, 860, 260, 160, 'far'], ['highlighter', 1660, 140, 200, 100, 'far']]), cue={'l1': 0.0, 'l2': 0.1, 't1': 0.2, 'm1': 0.3, 'l3': 0.45}))
shotdef('S07B', 22.9, {'layout': 'L-K29', 'fill': {
    's1': None,
    'c1': {'ic': 'keyword', 'data': {'word': '正规平台', 'en': 'LEGIT', 'exp': '国内正规、靠谱', 'icon': 'badge-check'}, 'tone': 'card', 'rect': CARD()}},
    'cue': {'c1': 0.3},
    'sc': sc('20261201_214159', WIN, remap=[[0, 0.3], [2.85, 0.3]],
             push=[{'at': 0.15, 'rect': [350, 220, 1200, 370], 'dur': 0.8}],
             ann=[{'type': 'mark', 'rect': [356, 294, 350, 56], 'at': 1.6, 'label': '漏洞悬赏', 'side': 'bottom'}])})
shotdef('S08', 25.75, {'layout': 'L-K29', 'fill': {
    's1': None,
    'c1': {'ic': 'stat', 'data': {'value': '6,671', 'unit': '家', 'label': '企业已入驻', 'note': '官网首页数据'}, 'tone': 'card', 'rect': CARD()}},
    'cue': {'c1': 0.9},
    'sc': sc('20261201_214159', WIN, remap=[[0, 3.03], [4.6, 3.03]],
             push=[{'at': 0.1, 'rect': [356, 250, 1194, 115], 'dur': 0.7}, {'at': 2.3, 'rect': [356, 540, 1194, 400], 'dur': 0.8}],
             ann=[{'type': 'mark', 'rect': [362, 260, 285, 98], 'at': 0.7, 'out': 2.2, 'label': '入驻企业', 'side': 'bottom'},
                  {'type': 'mark', 'rect': [378, 866, 214, 42], 'at': 3.5, 'label': '漏洞申报通道', 'side': 'top'}],
             mask=BT_LOGOS)})
shotdef('S09', 30.35, {'layout': 'L-K24', 'fill': {
    't1': title('只在授权\n范围内挖', 104, [64, 128, 560, 240]),
    'l1': img(G('chalk_circle'), [64, 400, 560, 440], DIECUT),
    'l2': shot(SH('butian_help'), '补天 · 平台规则', -4, [1240, 640, 616, 400]),
    'c1': {'ic': 'nest', 'data': {'outer': {'name': '平台规则', 'en': 'PLATFORM RULES'},
           'zones': [{'name': '授权资产', 'en': 'IN SCOPE', 'session': {'text': '按规则挖洞', 'icon': 'shield-check'}, 'items': [{'text': '厂商登记的网站', 'icon': 'globe'}]},
                     {'name': '授权外资产', 'en': 'OUT OF SCOPE', 'items': [{'text': '没登记的系统', 'icon': 'server'}]}],
           'cross': {'from': 0, 'to': [1, 0], 'label': '不碰'}}, 'rect': [656, 104, 1200, 560]}},
    'cue': {'t1': 0.1, 'l1': 0.3, 'c1': 0.7, 'l2': 1.6},
    'deco': [[656, 690, 'SCOPE · 授权边界']]})
shotdef('S10', 34.2, {'layout': 'L-K29', 'fill': {
    's1': None,
    'c1': {'ic': 'keyword', 'data': {'word': '提交上去', 'en': 'SUBMIT', 'exp': '交给平台审核', 'icon': 'file-check'}, 'tone': 'card', 'rect': CARD()}},
    'cue': {'c1': 2.75},
    'sc': sc('report', WIN, remap=[[0, 24.0], [3.6, 24.0]],
             push=[{'at': 0.15, 'rect': [200, 660, 1190, 420], 'dur': 0.8}],
             ann=[{'type': 'mark', 'rect': [404, 714, 968, 340], 'at': 1.1, 'label': '漏洞报告', 'side': 'top'}],
             mask=REPORT_URL)})
shotdef('S11', 37.8, {'layout': 'L-N24', 'fill': {
    't1': title('审核通过 → {{到账}}', 104, [64, 104, 1200, 128]),
    'l1': lab('提交报告', 64, 'c'), 'l2': lab('拿到赏金', 64, 'c'),
    'm1': None, 'm2': img(G('report_booklet'), [300, 380, 520, 400]),
    'm3': img(G('phone_4000'), [1150, 250, 420, 720]), 'm4': None,
    'l3': tag('审核', 'aux', icon='badge-check', rect=[752, 470, 320, 84]),
    'l4': lab('等级不同，赏金不同', 52, 'c dim', [64, 860, 1100, 72])},
    'cue': {'t1': 0.0, 'm2': 0.05, 'l1': 0.1, 'l3': 0.15, 'm3': 0.45, 'l2': 0.5, 'l4': 0.6},
    'lines': [[840, 580, 1120, 580, 1]], 'deco': [[64, 248, 'REVIEW → PAYOUT']]})
shotdef('S12', 40.3, {'layout': 'L-K21', 'fill': {
    'p1': img(G('grad_door'), [160, 140, 860, 860], DIECUT),
    'c1': {'ic': 'list', 'data': {'title': '经验 → 求职', 'items': [{'text': '漏洞报告', 'state': 'done'}, {'text': '项目经验', 'state': 'done'}, {'text': '毕业拿 offer', 'state': 'now'}], 'img': G('contract_pen')}, 'tone': 'card'}},
    'cue': {'p1': 0.2, 'c1': 1.5},
    'co': [{'from': [700, 360], 'to': [820, 170], 'label': '全程合法合规', 'en': 'LEGAL & COMPLIANT'}],
    'bokeh': [[1100, 960, 90], [140, 860, 100]], 'deco': [[1184, 900, 'CAREER · 实战经验 = 简历']]})

# ③ 漏洞盒子 --------------------------------------------------------------------
shotdef('S13', 45.6, dict(chapter(2, '漏洞盒子', 'FOR BEGINNERS', 'logo_vulbox_plate', '{{漏洞}}盒子', '非常适合新手入门挖洞', 'training_wheels',
                                  [['ruler', 1600, 120, 260, 160, 'far'], ['lanyard', 1700, 820, 160, 170, 'far']]), cue={'l1': 0.05, 'l2': 0.2, 't1': 0.4, 'm1': 1.6, 'l3': 1.8}))
shotdef('S14', 49.5, {'layout': 'L-N11', 'fill': {
    'p1': None, 'm1': None, 'l1': None, 'l2': None,
    'c1': {'ic': 'keyword', 'data': {'word': '门槛低', 'en': 'LOW BAR', 'exp': '有新手任务带着做', 'img': G('low_hurdle')}, 'tone': 'card', 'rect': CARD(140, 340)},
    'c2': {'ic': 'keyword', 'data': {'word': '合规性强', 'en': 'COMPLIANT', 'exp': '目标都有授权'}, 'tone': 'hot', 'rect': CARD(520, 340)}},
    'cue': {'c1': 1.2, 'c2': 1.95},
    'sc': sc('20261201_202413', WIN, remap=[[0, 2.5], [3.0, 2.5]],
             push=[{'at': 0.1, 'rect': [290, 340, 1320, 720], 'dur': 0.7}],
             ann=[{'type': 'mark', 'rect': [836, 350, 240, 54], 'at': 0.6}])})
shotdef('S15', 52.5, {'layout': 'L-K29', 'fill': {
    's1': img(G('auth_folder'), [1440, 130, 400, 330]),
    'c1': {'ic': 'keyword', 'data': {'word': '已获授权', 'en': 'AUTHORIZED', 'exp': '企业官方项目', 'icon': 'shield-check'}, 'tone': 'hot', 'rect': CARD(500, 380)}},
    'cue': {'s1': 2.3, 'c1': 2.5},
    'sc': sc('20261201_215954', WIN, remap=[[0, 1.0], [3.6, 1.0]],
             push=[{'at': 0.1, 'rect': [20, 330, 1500, 700], 'dur': 0.7}],
             ann=[{'type': 'mark', 'rect': [400, 384, 300, 50], 'at': 1.2, 'label': '企业官方', 'side': 'right'}],
             mask=VB_LOGOS)})
shotdef('S16', 56.1, {'layout': 'L-K08', 'scene': 'B', 'fill': {
    't1': title('零基础，也能从 {{0}} 到 1', 104, [64, 104, 1400, 140]),
    'c1': {'ic': 'skill', 'data': {'lv': '00', 'name': '零基础', 'state': 'done', 'img': G('blank_notebook')}, 'rect': [64, 330, 520, 440]},
    'c2': {'ic': 'skill', 'data': {'lv': '01', 'name': '实战积累', 'state': 'done', 'icon': 'target'}, 'rect': [700, 330, 520, 440]},
    'c3': {'ic': 'skill', 'data': {'lv': '02', 'name': '项目履历', 'state': 'now', 'pct': 70, 'img': G('portfolio')}, 'rect': [1336, 330, 520, 440]},
    'c4': None, 'c5': None, 'c6': None, 'c7': None},
    'cue': {'t1': 0.1, 'c1': 0.4, 'c2': 1.9, 'c3': 2.85},
    'lines': [[584, 550, 700, 550, 'aux'], [1220, 550, 1336, 550, 1]],
    'deco': [[64, 290, 'ROADMAP · 0 → 1'], [1336, 800, '沉淀项目履历']]})

# ④ 攻防世界 --------------------------------------------------------------------
shotdef('S17', 60.8, dict(chapter(3, '攻防世界', 'PRACTICE RANGE', 'logo_gfsj_plate', '{{攻防}}世界', '零基础的线上练习靶场', 'target',
                                  [['ruler', 1600, 860, 260, 160, 'far'], ['usb', 1680, 130, 180, 110, 'far']]), cue={'l1': 0.0, 'l2': 0.05, 't1': 0.05, 'm1': 0.1, 'l3': 0.15}))
shotdef('S17B', 62.6, {'layout': 'L-K29', 'fill': {
    's1': None,
    'c1': {'ic': 'keyword', 'data': {'word': '练习靶场', 'en': 'PRACTICE RANGE', 'exp': '线上做实操题', 'icon': 'target'}, 'tone': 'card', 'rect': CARD()}},
    'cue': {'c1': 1.0},
    'sc': sc('20261201_201216', WIN, remap=[[0, 5.0], [2.8, 7.0]],
             push=[{'at': 0.1, 'rect': [190, 280, 1520, 620], 'dur': 0.7}],
             ann=[{'type': 'mark', 'rect': [832, 288, 126, 46], 'at': 0.8, 'label': '实操练习', 'side': 'top'}])})
shotdef('S18', 65.4, {'layout': 'L-K01', 'fill': {
    't1': title('三个层级，\n一级级{{往上练}}', 104, [64, 160, 520, 300]),
    'l1': img(G('belts'), [64, 520, 512, 360], DIECUT),
    'c1': None,
    'c2': {'ic': 'tier', 'data': {'level': '高阶', 'en': 'ADVANCED', 'desc': '难题、赛题真题', 'value': 'LV 3', 'band': 'hot'}, 'tone': 'lit'},
    'c3': {'ic': 'tier', 'data': {'level': '进阶', 'en': 'INTERMEDIATE', 'desc': '常见漏洞实操', 'value': 'LV 2', 'band': 'card'}, 'tone': 'lit'},
    'c4': {'ic': 'tier', 'data': {'level': '入门', 'en': 'BEGINNER', 'desc': '零基础也能上手', 'value': 'LV 1', 'band': 'card'}, 'tone': 'lit'},
    'm1': None, 'm2': img(G('target')), 'm3': None, 'm4': None},
    'cue': {'t1': 0.1, 'l1': 0.4, 'c4': 1.15, 'c3': 1.8, 'c2': 2.45, 'm2': 2.6},
    'deco': [[608, 980 - 80, 'LEVELS · 入门 → 进阶 → 高阶']]})
shotdef('S19', 70.2, {'layout': 'L-K10', 'fill': {
    'p1': {'ic': 'verdict', 'data': {'text': '都有合适的题练', 'en': 'SOMETHING FOR EVERYONE', 'mark': '✓'}, 'tone': 'lit', 'rect': [560, 120, 800, 220]},
    'c1': {'ic': 'chip', 'data': {'name': '网安萌新', 'en': 'NEWBIE', 'sub': '刚入门', 'icon': 'user-round', 'img': G('newbie')}, 'tone': 'card'},
    'l1': lab('+', 72, 'num c'),
    'c2': {'ic': 'chip', 'data': {'name': '筑基期选手', 'en': 'FOUNDATION', 'sub': '打好基础了', 'icon': 'user-round', 'img': G('cultivator')}, 'tone': 'card'},
    'l2': lab('从入门题做起', 52, 'c'), 'l3': lab('挑进阶、高阶题', 52, 'c')},
    'cue': {'c1': 0.5, 'l2': 0.9, 'l1': 1.6, 'c2': 1.9, 'l3': 2.4, 'p1': 4.0},
    'bokeh': [[1760, 960, 90], [160, 960, 90]]})
shotdef('S20', 76.0, {'layout': 'L-K29', 'fill': {
    's1': shot(SH('gfsj_home'), '攻防世界 · 赛事日历', 0, [64, 104, 1632, 900], mark=[0.63, 0.765, 0.26, 0.045], note='奖金 ¥50000'),
    'c1': {'ic': 'keyword', 'data': {'word': '线上竞赛', 'en': 'CTF CONTEST', 'exp': '名次靠前有奖金', 'icon': 'award', 'img': G('trophy')}, 'tone': 'card', 'rect': [1328, 120, 528, 400]}},
    'cue': {'s1': 0.1, 'c1': 2.6}, 'amb': [['ruler', 1660, 120, 220, 130, 'far']]})
shotdef('S21', 80.45, {'layout': 'L-K11', 'fill': {
    'p1': img(G('wheat'), [636, 140, 648, 820]),
    'l1': lab('经验<small>EXPERIENCE</small>', 140, 'disp r'),
    'l2': lab('经济<small>INCOME</small>', 140, 'disp')},
    'cue': {'p1': 0.05, 'l1': 0.6, 'l2': 0.9},
    'co': [{'from': [960, 300], 'to': [960, 150], 'label': '双丰收', 'en': 'DOUBLE HARVEST', 'hot': True}],
    'deco': [[860, 980, 'HARVEST · 经验 + 经济']], 'amb': [['earbuds', 1620, 860, 240, 160, 'far']]})

# ⑤ 等级科普 --------------------------------------------------------------------
shotdef('S22', 83.3, {'layout': 'L-K01', 'fill': {
    't1': title('漏洞分\n{{4}} 个等级', 104, [64, 160, 512, 300]),
    'l1': img(G('gauge'), [96, 500, 440, 400]),
    'c1': {'ic': 'tier', 'data': {'level': '严重', 'en': 'CRITICAL', 'desc': '危害最大', 'value': 'LV 4', 'band': 'hot'}, 'tone': 'lit'},
    'c2': {'ic': 'tier', 'data': {'level': '高危', 'en': 'HIGH', 'desc': '影响很大', 'value': 'LV 3', 'band': 'card'}, 'tone': 'lit'},
    'c3': {'ic': 'tier', 'data': {'level': '中危', 'en': 'MEDIUM', 'desc': '要一定条件', 'value': 'LV 2', 'band': 'card'}, 'tone': 'lit'},
    'c4': {'ic': 'tier', 'data': {'level': '低危', 'en': 'LOW', 'desc': '影响有限', 'value': 'LV 1', 'band': 'card'}, 'tone': 'lit'},
    'm1': None, 'm2': None, 'm3': None, 'm4': None},
    'cue': {'t1': 0.1, 'l1': 0.4, 'c1': 1.75, 'c2': 2.25, 'c3': 2.7, 'c4': 3.15},
    'deco': [[64, 128, 'SEVERITY · 科普']]})
shotdef('S23', 88.1, {'layout': 'L-N23', 'fill': {
    't1': title('低危 vs\n高危', 104, [64, 160, 448, 260]),
    'l1': lab('高危、严重<br>{{四位数}}起步', 56, 'wrap', [64, 460, 448, 200]),
    'm1': shot(SH('butian_reward'), '补天奖励标准', -2, [544, 104, 660, 780], mark=[0.12, 0.63, 0.5, 0.13], note='高危 ¥3000–10000'),
    'm3': shot(SH('bounty_500'), '低危 ¥500', 3, [1240, 104, 400, 580]),
    'm2': shot(SH('vulbox_levels'), '严重 ¥5000+', -2, [1256, 690, 600, 250]),
    'c1': None},
    'cue': {'t1': 0.1, 'm3': 0.2, 'm1': 1.6, 'm2': 2.3, 'l1': 3.2}, 'deco': [[64, 128, 'BOUNTY · 低危 / 高危 / 严重']]})
shotdef('S24', 93.1, {'layout': 'L-N14', 'fill': {
    'p1': img(P('hacker'), [64, 104, 720, 920], 'photo'),
    't1': title('等级越高\n{{回报越多}}', 104, [880, 104, 976, 260]),
    'c1': {'ic': 'bars', 'data': {'items': [{'name': '低危', 'value': 800, 'unit': '元'}, {'name': '中危', 'value': 3000, 'unit': '元'}, {'name': '高危', 'value': 10000, 'unit': '元', 'hot': True}],
                                  'note': '补天通用漏洞奖励标准 · 各档上限'}, 'rect': [880, 400, 976, 600]},
    'c2': None, 'c3': None, 'm1': None, 'm2': None, 'm3': None},
    'cue': {'p1': 0.1, 't1': 0.3, 'c1': 0.9}, 'deco': [[96, 136, 'ON THE JOB · 白帽日常']]})

# ⑥ 合规提醒 --------------------------------------------------------------------
shotdef('S25', 98.7, {'layout': 'L-K06', 'fill': {
    'm1': {'ic': 'keyword', 'data': {'word': '重点提醒', 'en': 'AUTHORIZED TESTING ONLY', 'exp': '只测平台授权范围', 'icon': 'shield-alert'}, 'tone': 'aux', 'rect': [160, 148, 1600, 312]},
    'c1': {'ic': 'quote', 'data': {'text': '所有测试必须严格遵守平台授权范围，\n[[未经授权]]不得对任何系统进行测试', 'src': '否则可能承担法律责任', 'img': G('gavel')}, 'rect': [160, 496, 1600, 416]}},
    'cue': {'m1': 0.6, 'c1': 1.7}, 'deco': [[160, 112, 'REMINDER · 合法合规底线']]})

shots = []
for i, (sid, t0, spec) in enumerate(S):
    t1 = S[i + 1][1] if i + 1 < len(S) else TOTAL
    sp = dict(spec, id=sid, dur=round(t1 - t0, 3), ambBase=AMB)
    sp['t0'] = t0
    shots.append(sp)
assert abs(sum(s['dur'] for s in shots) - TOTAL) < 1e-6
json.dump({'id': 'BM03', 'prefix': 'BM03', 'title': '大学生合法兼职：3 个正规挖洞平台',
           'note': '镜头表由 make_episode.py 生成，不要手改。t0 = 镜头在成片里的起点（秒）。',
           'voice': 'footage/src/图片和附件/bw03.mp3', 'shots': shots},
          open(os.path.join(EP, 'episode.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(shots), '个镜头，总长', round(sum(s['dur'] for s in shots), 2), 's')
