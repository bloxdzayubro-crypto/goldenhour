#!/usr/bin/env python3
"""ゲームのクライアント(chunks/*textureNameTable*.js)から、テクスチャ名の表を取り出して、tools/_client/texture_names.txt に書く。
シェーダーの bloxdTextureId* の名前を、公式コンパイラで検証するのに要る(名前の表が空だと、全部「そんなテクスチャは無い」になる)。
使い方: python extract_texture_names.py <クライアントの chunks フォルダ>"""
import glob
import os
import re
import sys

chunks = sys.argv[1]
f = glob.glob(os.path.join(chunks, "*textureNameTable*.js"))[0]
s = open(f, encoding="utf-8", errors="replace").read()
m = re.search(r'const \w+="(lava0.*?)"', s, re.S)
names = m.group(1).split(chr(92) + "n")  # ファイルの中では、改行が「\n」の 2 文字で書かれている
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_client", "texture_names.txt")
open(out, "w", encoding="utf-8").write("\n".join(names))
print(len(names), "個 →", out)
print("雪に関する名前:", [n for n in names if "snow" in n])
