#!/bin/sh
# 按正式网址 https://www.chinichi.com/music/ 构建，并打成给主机上传用的 zip 包。
set -e
cd "$(dirname "$0")"
SITE_URL=https://www.chinichi.com SITE_PREFIX=/music python3 build.py
rm -f 知日音乐官网_music.zip
(cd _site && zip -qr ../知日音乐官网_music.zip . -x '.DS_Store')
python3 build.py >/dev/null   # 恢复成本地预览用的构建
ls -lh 知日音乐官网_music.zip
