#!/usr/bin/env python3
"""BM03 用户素材处理：按《打码清单.md》打码 / 裁切截图，抠 AI 智能体图标，截图贴进手机 → assets/shots/、assets/gen/。
原图不动（footage/src/ 不进 git）；坐标是原图像素 (x0, y0, x1, y1)。用户素材保留原色，不过 grade.py。
用法（仓库根目录）：python3 -I episodes/BM03_三个挖洞平台/redact.py"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw

EP = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(EP))
SRC = os.path.join(EP, 'footage', 'src', '图片和附件')
FR = os.path.join(EP, 'footage', 'frames')
OUT = os.path.join(EP, 'assets', 'shots'); os.makedirs(OUT, exist_ok=True)
SLATE = json.load(open(os.path.join(ROOT, 'tokens', 'brand.json'), encoding='utf-8'))['color']['slate']['hex']

# 输出名: (原文件, 裁切框 或 None, [遮挡框])
JOBS = {
    'logo_butian': ('image 2.png', None, []),                 # 本期主题平台，不打码
    'logo_vulbox': ('image 3.png', None, []),
    'logo_gfsj': ('image 5.png', None, []),
    'bounty_5000_notice': ('image 10.png', None, []),         # 原图已打码；左上漏洞盒子 logo 是本期平台
    'bounty_2000': ('image 4.png', None, []),                 # 原图已涂掉账号、时间
    'bounty_4000': ('image 7.png', None, []),                 # 无水印版（见剪辑思路 Q1）
    'bounty_500': ('image.png', (0, 52, 571, 1215), []),      # 裁掉状态栏（应用图标）和底部导航条
    'butian_help': ('image 9.png', None, [(598, 143, 872, 172)]),                 # 正文链接
    'butian_reward': ('image 1.png', None, []),
    'gfsj_home': ('局部截取_20261201_200807.png', None, [(1290, 670, 1820, 750), (2230, 1345, 2440, 1378)]),  # 横幅链接 ×2
    # 漏洞盒子项目大厅：截一行带「严重」区间的赏金（logo 列不在裁切范围里）
    'vulbox_levels': (os.path.join(FR, '20261201_215954', '00031.jpg'), (400, 866, 800, 972), []),   # 「赏金范围 ¥5000–¥10000 严重」那一格
}
for name, (src, crop, boxes) in JOBS.items():
    p = src if os.path.isabs(src) else os.path.join(SRC, src)
    im = Image.open(p); im = im.convert('RGBA' if im.mode in ('RGBA', 'LA', 'P') else 'RGB'); d = ImageDraw.Draw(im)
    for b in boxes: d.rounded_rectangle(b, radius=6, fill=SLATE)
    if crop: im = im.crop(crop)
    if name == 'gfsj_home':   # 底部补一条页面底色：框选「奖金 ¥50000」那一行时，标注不会被窗口下沿切掉
        c = Image.new(im.mode, (im.width, im.height + 260), im.getpixel((20, im.height - 4))); c.paste(im, (0, 0)); im = c
    im.save(os.path.join(OUT, name + '.png'), optimize=True)
    print(name, im.size, len(boxes))

run = lambda *a: subprocess.run([sys.executable, '-I', *a], check=True)
# AI 智能体图标：白底 → 透明（不调色）
run(os.path.join(ROOT, 'tools', 'cutout.py'), 'object', os.path.join(SRC, '生成指定图片并压缩 (1).png'), os.path.join(OUT, 'agent_icon.png'), '--fill-holes')
# 手持手机：生成图是黑屏 → 放大 3 倍、把屏幕刷成白（footage/tmp/phone_white.png，由 post.py 生成）→ device_paste 贴截图
GEN = os.path.join(EP, 'assets', 'gen')
# 截图是横的 / 方的，直接贴会被拉成竖条：先按屏幕比例（757 : 1643）补底色成竖图，截图居中，再贴
for shot, out, bg in (('bounty_5000_notice', 'bm03_phone_5000', (236, 236, 236)), ('bounty_4000', 'bm03_phone_4000', (247, 247, 247))):
    s = Image.open(os.path.join(OUT, shot + '.png')).convert('RGB'); W = 1000; H = round(W * 1643 / 757)
    s = s.resize((W, round(s.height * W / s.width)), Image.LANCZOS); c = Image.new('RGB', (W, H), bg); c.paste(s, (0, (H - s.height) // 2 - 120))
    tmp = os.path.join(EP, 'footage', 'tmp', shot + '_portrait.png'); c.save(tmp)
    run(os.path.join(ROOT, 'tools', 'device_paste.py'), os.path.join(EP, 'footage', 'tmp', 'phone_white.png'), tmp, os.path.join(GEN, out + '.png'))
    print(out)

# 平台 logo 牌：三个 logo 统一放在纸白圆角牌上（攻防世界是浅蓝字，不能直接压在炭黑底上；补天自带深蓝底，当成牌芯）
import numpy as np
PAPER = json.load(open(os.path.join(ROOT, 'tokens', 'brand.json'), encoding='utf-8'))['color']['paper']['hex']
def plate(name, target_h, white_to_alpha=False, pad=0.22):
    lg = Image.open(os.path.join(OUT, name + '.png')).convert('RGBA')
    if white_to_alpha:   # 漏洞盒子 logo 是白底：白 → 透明
        a = np.array(lg).astype(int); w = (a[:, :, :3].min(2) - 200).clip(0, 55) / 55.0
        a[:, :, 3] = (255 * (1 - w)).astype(int); lg = Image.fromarray(a.astype('uint8'))
    k = target_h / lg.height; lg = lg.resize((round(lg.width * k), target_h), Image.LANCZOS)
    p = round(target_h * pad); W, H = lg.width + 2 * p, lg.height + 2 * p
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(c).rounded_rectangle((0, 0, W - 1, H - 1), radius=round(H * 0.22), fill=PAPER)
    c.alpha_composite(lg, (p, p)); c.save(os.path.join(OUT, name + '_plate.png')); print(name + '_plate', c.size)
plate('logo_butian', 224); plate('logo_vulbox', 176, white_to_alpha=True); plate('logo_gfsj', 200)

# 黑客工位视频：分镜和 AE 里先用静帧（1.0s，DELL logo 盖实色块），成片渲染时换回动态版（同一个打码块）
PH = os.path.join(EP, 'assets', 'photos'); os.makedirs(PH, exist_ok=True)
im = Image.open(os.path.join(FR, 'hacker', '00031.jpg')).convert('RGB'); ImageDraw.Draw(im).rounded_rectangle((470, 565, 605, 630), radius=6, fill=SLATE)
im.save(os.path.join(PH, 'hacker.jpg'), quality=90); print('hacker', im.size)
