"""program.src.html → portfolio/program/index.html
ポートフォリオのCSSを取り込み、日本語の改行位置をBudouXで整える。
使い方: python3 src/build_program.py  （pip install budoux beautifulsoup4）"""
import os, re, budoux
from bs4 import BeautifulSoup
here = os.path.dirname(os.path.abspath(__file__))
pf = open(os.path.join(here, 'index.src.html'), encoding='utf-8').read()
a = pf.index('<style>') + len('<style>'); b = pf.index('</style>', a)
css = pf[a:b].replace('url(assets/', 'url(../assets/')
src = open(os.path.join(here, 'program.src.html'), encoding='utf-8').read()
src = src.replace('/*PFCSS*/', css).replace('<!--MAILROW-->', '')
soup = BeautifulSoup(src, 'html.parser')
parser = budoux.load_default_japanese_parser()
sel = 'h1,h3,p,li>div,summary,td,.fit>div,.fast span,.bhead>span:first-child,.lc-t small,.lc-t b,.stop p,.warn li,.item p,.tm small,.who2,.pillar small,.lead2'
done = set()
for el in soup.select(sel):
    if any(id(p) in done for p in el.parents): continue
    cls = el.get('class') or []
    if 'h3d' in cls or 'marker' in cls: continue
    if el.find(['div', 'p', 'ul', 'ol', 'table', 'h1', 'h2', 'h3', 'svg']): continue
    inner = el.decode_contents()
    if not any('぀' <= c <= '鿿' for c in inner): continue
    el.clear(); el.append(BeautifulSoup(parser.translate_html_string(inner), 'html.parser')); done.add(id(el))
out = os.path.join(here, '..', 'portfolio', 'program', 'index.html')
open(out, 'w', encoding='utf-8').write('<!doctype html>\n' + str(soup).replace('<!DOCTYPE html>', '', 1).lstrip())
print('ok', len(done))
