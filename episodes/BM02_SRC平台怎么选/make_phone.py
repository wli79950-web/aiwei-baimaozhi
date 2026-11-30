#!/usr/bin/env python3
"""BM02 手持手机（S02）：用户生图是白底黑屏。
1. rembg 会把伸出画面的手腕抠掉，这里改用「从四边泛洪去白底」抠图；
2. 过 tools/grade.py 统一调色；
3. 屏幕位置是手量的圆角矩形（黑屏有反光，自动找屏不稳），屏幕内容 = 截图底色 + 截图按屏宽缩放（截图保留原色，
   顶部被截断的半行时间裁掉），再画回刘海。
用法（仓库根目录）：python3 -I episodes/BM02_SRC平台怎么选/make_phone.py"""
import os, subprocess, sys
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage
EP = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(EP))
src = os.path.join(EP, 'footage/gen_user/bm02_generated_images/bm02_phone_hand.jpg')
tmp = os.path.join(EP, 'footage/gen/tmp'); os.makedirs(tmp, exist_ok=True)
im = np.asarray(Image.open(src).convert('RGB')).astype(np.int16)
white = (im.min(axis=2) > 232) & ((im.max(axis=2) - im.min(axis=2)) < 14)
lab, _ = ndimage.label(white)
edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
fg = ndimage.binary_opening(ndimage.binary_fill_holes(~np.isin(lab, list(edge))), iterations=2)
a = Image.fromarray((fg * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
out = Image.fromarray(im.astype(np.uint8)); out.putalpha(a); out = out.crop(out.getbbox())
cut = os.path.join(tmp, 'bm02_phone_hand_cut.png'); out.save(cut)
graded = os.path.join(tmp, 'bm02_phone_hand_graded.png')
subprocess.run([sys.executable, '-I', os.path.join(ROOT, 'tools/grade.py'), cut, graded], check=True)
ph = Image.open(graded).convert('RGBA')
X0, Y0, X1, Y1, R = 388, 20, 637, 576, 30                     # 屏幕（抠图后坐标）
W, H = X1 - X0, Y1 - Y0
shot = Image.open(os.path.join(EP, 'footage/src/图片和附件/补天已忽略.jpg')).convert('RGB')
shot = shot.crop((0, 30, shot.width, shot.height))            # 裁掉被截断的时间
bgc = shot.getpixel((8, shot.height - 8))
scr = Image.new('RGB', (W, H), bgc)
s = shot.resize((W, round(shot.height * W / shot.width)), Image.LANCZOS)
scr.paste(s, (0, round(H * 0.16)))
m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, W - 1, H - 1], R, fill=255)
ph.paste(scr, (X0, Y0), m)
d = ImageDraw.Draw(ph); cx = (X0 + X1) // 2
d.rounded_rectangle([cx - 55, Y0 - 2, cx + 55, Y0 + 22], 11, fill=(28, 28, 30, 255))   # 刘海
ph.save(os.path.join(EP, 'assets/gen/bm02_phone_ignored.png'))
p = os.path.join(EP, 'assets/gen/bm02_phone_hand.png')
if os.path.exists(p): os.remove(p)
print('ok', ph.size)
