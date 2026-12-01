#!/usr/bin/env python3
"""BM03 字幕：脚本原文（按音频版本）+ 音频转写的说话时间段 → SRT（整片一份 + 分镜头一份）。
每个镜头的原文在 [t0, t1) 里按「有声时间」逐字摊开（静音段不分配字），再按标点切成 ≤ 16 字一条。
引导语（收藏 / 关注）不进字幕，但照样占时间。产物：out/BM03_字幕.srt、out/BM03_字幕_分镜头.srt。"""
import json, os, re
EP = os.path.dirname(os.path.abspath(__file__))
SEG = json.load(open(os.path.join(EP, 'footage', 'segs.json'), encoding='utf-8'))
E = json.load(open(os.path.join(EP, 'episode.json'), encoding='utf-8'))
TEXT = {  # [[...]] = 引导语：占时间，不出字幕。音频开头比脚本多一个「现在」，按音频
 'S01': '现在大学里最暴利|且绝对合法的兼职是什么？', 'S02': '不是摇奶茶，也不是送外卖，',
 'S03': '而是用AI智能体|在宿舍帮大企业「找漏洞」。', 'S04': '只要你能找出|他们网站的一个高危漏洞，',
 'S05': '哪怕你不去上班，企业也会乖乖给你打款|四位数起步的赏金。',
 'S06': '记住下面这三个正规平台，每一个|都是大学生的搞钱宝地……',
 'S07': '第一个，补天SRC，', 'S07B': '国内正规且靠谱的漏洞悬赏平台，',
 'S08': '各大企业以及中小厂商|都在上面开设了漏洞申报通道，', 'S09': '只要你按照平台的规则挖洞，不碰授权外的资产，',
 'S10': '把挖到的漏洞整理成漏洞报告，提交上去，', 'S11': '审核通过就能拿到对应的赏金。',
 'S12': '全程合法合规，这些经验积累起来之后，毕业找工作|就不是难事了。',
 'S13': '第二个，漏洞盒子，非常适合新手入门挖洞，', 'S14': '它的优势就是门槛低，合规性强，',
 'S15': '所有测试目标|都已经获得了企业官网授权，', 'S16': '零基础的人可以在这里|完成从0-1的实战积累，沉淀项目履历。',
 'S17': '第三个，攻防世界，', 'S17B': '适配零基础的线上网安练习靶场，', 'S18': '里面包含了入门、进阶、高阶|三个层级的实操题目。',
 'S19': '不管你是网安萌新，还是网安筑基期选手，都能在这里|找到合适的训练项目，',
 'S20': '另外平台还会举办线上竞赛，名次靠前的|还能拿到奖励，', 'S21': '成功实现经验和经济的双丰收。',
 'S22': '最后给你科普一下，漏洞会分|严重、高危、中危和低危，', 'S23': '低危赏金相对少一点，高危和严重赏金|有机会拿四位数起步。',
 'S24': '等级越高回报越多，想入门网安挖洞的同学，[[建议收藏起来慢慢学。]]',
 'S25': '最后重点提醒：所有测试|必须严格遵守平台授权范围，未经授权|不得对任何系统进行测试，否则可能承担法律责任。',
}
MAXC = 16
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
    parts = [p for p in re.split(r'(?<=[，。！？；：、,…|])', text) if p]
    out, cur = [], ''
    for p in parts:
        if W(cur.replace('|', '')) + W(p.rstrip('，。；：、,|').replace('|', '')) <= MAXC: cur += p; continue
        if cur: out.append(cur); cur = ''
        toks = re.findall(r'[A-Za-z0-9+%/.]+|.', p)                # 英文单词、数字不拆开
        for tk in toks:
            if W(cur) + W(tk) > MAXC and cur: out.append(cur); cur = ''
            cur += tk
    if cur: out.append(cur)
    return out
def ts(t): ms = round(t * 1000); return f'{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}'
def clean(c): return re.sub(r'[，。；：、,…|]+$', '', c.replace('|', '')).strip()
full, per = [], []
for s in E['shots']:
    t0, t1 = s['t0'], s['t0'] + s['dur']; iv = voiced(t0, t1); raw = TEXT[s['id']]
    pieces = re.split(r'(\[\[.*?\]\])', raw); L = sum(len(p.strip('[]').replace('|', '')) for p in pieces); pos = 0; k = 0
    for p in pieces:
        guide = p.startswith('[[')
        body = p[2:-2] if guide else p
        for c in ([body] if guide else chunks(body)):
            n = len(c.replace('|', '')); a, b = at(iv, pos / L), at(iv, (pos + n) / L); pos += n
            if guide or not clean(c): continue
            full.append((a, b, clean(c))); k += 1
            per.append((s['id'], a - t0, b - t0, clean(c)))
os.makedirs(os.path.join(EP, 'out'), exist_ok=True)
with open(os.path.join(EP, 'out', 'BM03_字幕.srt'), 'w', encoding='utf-8') as f:
    for i, (a, b, c) in enumerate(full, 1): f.write(f'{i}\n{ts(a)} --> {ts(b)}\n{c}\n\n')
D = os.path.join(EP, 'out', 'srt_分镜头'); os.makedirs(D, exist_ok=True)
for sid in dict.fromkeys(x[0] for x in per):          # 每个镜头一份，时间归零，可直接配单镜头渲染 / 单镜头 AE 包
    with open(os.path.join(D, f'BM03_{sid}.srt'), 'w', encoding='utf-8') as f:
        for i, (_, a, b, c) in enumerate([x for x in per if x[0] == sid], 1): f.write(f'{i}\n{ts(a)} --> {ts(b)}\n{c}\n\n')
print(len(full), '条字幕')
