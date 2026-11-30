#!/usr/bin/env python3
"""BM02 字幕（竖屏，56px，一行 ≤ 15 字）：脚本原文（按音频版本）+ 音频转写的说话时间段 → SRT（整片一份 + 分镜头一份）。
每个镜头的原文在 [t0, t1) 里按「有声时间」逐字摊开（静音段不分配字），再按标点切成 ≤ 16 字一条。
引导语（收藏 / 关注）不进字幕，但照样占时间。产物：out/BM02_字幕.srt、out/BM02_字幕_分镜头.srt。"""
import json, os, re
EP = os.path.dirname(os.path.abspath(__file__))
SEG = json.load(open(os.path.join(EP, 'footage', 'segs.json'), encoding='utf-8'))
E = json.load(open(os.path.join(EP, 'episode.json'), encoding='utf-8'))
TEXT = {  # 按音频版本（12.3s 处音频是「审核和规则」）；本期没有引导语
 'S01': '挖洞最快拿到赏金的捷径，就是先搞懂平台怎么发钱！',
 'S02': '80%以上的新手|交了漏洞却拿不到赏金，白忙活一场，',
 'S03': '根本原因就两个：|没选对平台，没摸透审核和规则。',
 'S04A': '首先选挖洞平台，', 'S04B': '新手优先选补天和漏洞盒子|这类正规的SRC平台，',
 'S05A': '直接用浏览器搜官网', 'S05B': '就能找到入口。',
 'S06': '我们先来看补天SRC平台，里面入驻的大厂和中小企业|成百上千，',
 'S07A': '你登录进去之后，切换到项目大厅，往下滑你就会看到有三个区域：',
 'S07B': '企业SRC、', 'S07C': '专属SRC', 'S07D': '和公益SRC。',
 'S08': '不管提交的是哪个区域的漏洞，都会经过至少一轮初审，再判定是否审核通过，并发放对应的奖励，如果企业SRC还要厂商复审。',
 'S09': '接下来说说它们三个有什么区别，',
 'S10': '专属SRC是短期项目，开放周期也就几天到十几天，参与的高手多竞争大，适合有实战经验的人冲榜拿奖。企业SRC长期开放，资产范围广漏洞类型多，难度中等，适合有基础的人深耕变现。而公益SRC门槛最低，审核标准也更宽松，不需要太深厚的技术功底，特别适合零基础新人|练手攒实战经历。',
 'S13': '这里要重点提醒大家一个点，很多新人刚入门|就盯着专属SRC项目，想冲高额赏金，结果测了一个星期，连漏洞突破口都没找出来，白白浪费时间；',
 'S14': '还有的人觉得公益SRC没含金量，觉得挖了没意义，这更是大错特错，',
 'S15': '基础打不牢，去专属SRC和企业SRC|怎么挖得出漏洞呢？',
 'S16': '所以大家注意，选区域一定要选匹配自身水平的，跳级硬刚大概率会得不偿失。',
 'S17A': '最后说句实在话，挖洞这行的回报虽然还不错，', 'S17B': '但前提一定是|得摸透挖洞和审核的规则。',
 'S18': '刚入门找不到方向的朋友不用慌。把握机会，踏实积累，相信大家都能拿到属于自己的收获。',
}
MAXC = 15  # 竖屏字幕一行约 15 字（STYLE 4.1）
def voiced(t0, t1):
    out = [(max(s['s'], t0), min(s['e'], t1)) for s in SEG if s['e'] > t0 and s['s'] < t1]
    return [(a, b) for a, b in out if b - a > 0.02] or [(t0, t1)]
def at(iv, frac):  # 有声时间的比例位置 → 绝对秒
    tot = sum(b - a for a, b in iv); x = frac * tot
    for a, b in iv:
        if x <= b - a: return a + x
        x -= b - a
    return iv[-1][1]
W = lambda s: sum(0.55 if ord(ch) < 128 else 1 for ch in s)   # 显示宽度：英文数字约半个汉字
def chunks(text):
    if '|' in text: return [c for part in text.split('|') for c in chunks(part)]   # | = 强制断行（不出现在字幕里）
    parts = [p for p in re.split(r'(?<=[，。！？；：、,])', text) if p]
    out, cur = [], ''
    for p in parts:
        if W(cur) + W(p.rstrip('，。；：、,')) <= MAXC: cur += p; continue
        if cur: out.append(cur); cur = ''
        toks = re.findall(r'[A-Za-z0-9+%/.]+|.', p)                # 英文单词、数字不拆开
        for tk in toks:
            if W(cur) + W(tk) > MAXC and cur: out.append(cur); cur = ''
            cur += tk
    if cur: out.append(cur)
    return out
def ts(t): ms = round(t * 1000); return f'{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}'
def clean(c): return re.sub(r'[，。；：、,]$', '', c).strip()
full, per = [], []
for s in E['shots']:
    t0, t1 = s['t0'], s['t0'] + s['dur']; iv = voiced(t0, t1); raw = TEXT[s['id']]
    pieces = re.split(r'(\[\[.*?\]\])', raw); L = sum(len(p.strip('[]').replace('|', '')) for p in pieces); pos = 0; k = 0
    for p in pieces:
        guide = p.startswith('[[')
        body = p[2:-2] if guide else p
        for c in ([body] if guide else chunks(body)):
            a, b = at(iv, pos / L), at(iv, (pos + len(c)) / L); pos += len(c)
            if guide or not clean(c): continue
            full.append((a, b, clean(c))); k += 1
            per.append((s['id'], a - t0, b - t0, clean(c)))
os.makedirs(os.path.join(EP, 'out'), exist_ok=True)
with open(os.path.join(EP, 'out', 'BM02_字幕.srt'), 'w', encoding='utf-8') as f:
    for i, (a, b, c) in enumerate(full, 1): f.write(f'{i}\n{ts(a)} --> {ts(b)}\n{c}\n\n')
D = os.path.join(EP, 'out', 'srt_分镜头'); os.makedirs(D, exist_ok=True)
for sid in dict.fromkeys(x[0] for x in per):          # 每个镜头一份，时间归零，可直接配单镜头渲染 / 单镜头 AE 包
    with open(os.path.join(D, f'BM02_{sid}.srt'), 'w', encoding='utf-8') as f:
        for i, (_, a, b, c) in enumerate([x for x in per if x[0] == sid], 1): f.write(f'{i}\n{ts(a)} --> {ts(b)}\n{c}\n\n')
print(len(full), '条字幕')
