#!/usr/bin/env bash
# BM03 原片准备：把用户素材包解到 footage/src/图片和附件/ 后，转录屏帧序列（30fps）+ 音频转写。
# 用法（仓库根目录）：bash episodes/BM03_三个挖洞平台/prep_footage.sh
set -e
E="$(cd "$(dirname "$0")" && pwd)"; S="$E/footage/src/图片和附件"; F="$E/footage/frames"
fr() { mkdir -p "$F/$2"; ffmpeg -v error -y -i "$S/$1" -vf fps=30 -q:v 2 "$F/$2/%05d.jpg"; echo "$2 $(ls "$F/$2" | wc -l) 帧"; }
fr 录屏_20261201_214159.mp4 20261201_214159
fr 录屏_20261201_202413.mp4 20261201_202413
fr 录屏_20261201_215954.mp4 20261201_215954
fr 录屏_20261201_201216.mp4 20261201_201216
fr "补天提交漏洞报告输入详细的漏洞描述、漏洞标题、图片-已加水印.mp4" report
fr "video_年薪100w挖来的黑客，每天上班..._0.mp4" hacker
# 口播转写（需要 models/ 里的 Paraformer，见 SETUP.md）；segs.json 已随源码包附带，可跳过
if [ ! -f "$E/footage/segs.json" ]; then
  ffmpeg -v error -y -i "$S/bw03.mp3" -ac 1 -ar 16000 "$E/footage/a16.wav"
  python3 -I "$(dirname "$E")/../tools/asr_segments.py" "$E/footage/a16.wav" "$E/footage/segs.json"
fi
