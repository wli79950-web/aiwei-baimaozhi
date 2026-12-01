#!/usr/bin/env python3
"""BM03 生图后期：按《生图清单.md》的「后期」一列，把 footage/gen_raw/*.jpg 抠图 / 调色 / 模切 → assets/gen/*.png。
用法（仓库根目录）：python3 -I episodes/BM03_三个挖洞平台/post.py [名字…]"""
import os, subprocess, sys
EP = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(EP))
RAW, CUT, OUT = (os.path.join(EP, *p) for p in (('footage', 'gen_raw'), ('footage', 'cut'), ('assets', 'gen')))
T = lambda n: os.path.join(ROOT, 'tools', n)
FILL = {'delivery_box', 'phone_hand', 'shield_badge', 'trophy', 'gauge'}
SC02 = {'balance', 'wall_crack', 'chalk_circle', 'grad_door', 'low_hurdle', 'newbie', 'cultivator', 'belts'}
run = lambda *a: subprocess.run([sys.executable, '-I', *a], check=True)
names = sys.argv[1:] or sorted(f[5:-4] for f in os.listdir(RAW) if f.endswith('.jpg'))
for n in names:
    src, dst = os.path.join(RAW, f'bm03_{n}.jpg'), os.path.join(OUT, f'bm03_{n}.png')
    if n in SC02:
        run(T('diecut.py'), src, dst)
    else:
        cut = os.path.join(CUT, f'bm03_{n}.png')
        run(T('cutout.py'), 'object', src, cut, *(['--fill-holes'] if n in FILL else []))
        run(T('grade.py'), cut, dst, *(['--sat', '0.3'] if n.startswith('amb_') else []))
    print('✓', n, flush=True)

# ---- 个别图的补救（自动抠图不理想的）--------------------------------------------
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
if not sys.argv[1:] or 'amb_lanyard' in names:
    # 白卡和白底几乎同色，rembg 抠掉了一块：rembg 结果 ∪ 卡片区域的阈值遮罩
    from rembg import remove, new_session
    rgb = Image.open(os.path.join(RAW, 'bm03_amb_lanyard.jpg')).convert('RGB'); g = np.array(rgb.convert('L')).astype(int)
    a = np.array(remove(rgb, session=new_session('isnet-general-use')))[:, :, 3] > 128
    card = np.zeros_like(a); card[400:905, 160:482] = (g < 250)[400:905, 160:482]
    m = a | ndimage.binary_fill_holes(ndimage.binary_opening(card, iterations=2))
    im = rgb.convert('RGBA'); im.putalpha(Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.0)))
    im = im.crop(im.getbbox()); cut = os.path.join(CUT, 'bm03_amb_lanyard.png'); im.save(cut)
    run(T('grade.py'), cut, os.path.join(OUT, 'bm03_amb_lanyard.png'), '--sat', '0.3'); print('✓ amb_lanyard（补救）')
if not sys.argv[1:] or 'phone_hand' in names:
    # 生成的手机是黑屏，device_paste 只认白屏：放大 3 倍（截图贴进去才清楚），屏幕刷白 → footage/tmp/phone_white.png（redact.py 用）
    im = Image.open(os.path.join(OUT, 'bm03_phone_hand.png')).convert('RGBA'); im = im.resize((im.width * 3, im.height * 3), Image.LANCZOS)
    a = np.array(im); m = (a[:, :, :3].mean(2) < 100) & (a[:, :, 3] > 200)
    lab, k = ndimage.label(m); sz = ndimage.sum(m, lab, range(1, k + 1))
    m = ndimage.binary_erosion(ndimage.binary_fill_holes(lab == (np.argmax(sz) + 1)), iterations=14)
    a[m, :3] = [242, 240, 235]; os.makedirs(os.path.join(EP, 'footage', 'tmp'), exist_ok=True)
    Image.fromarray(a).save(os.path.join(EP, 'footage', 'tmp', 'phone_white.png')); print('✓ phone_hand → phone_white')
