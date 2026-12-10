# -*- coding: utf-8 -*-
"""dating-data-factcheck: 把统一友链数据源的卡片文案补进 i18n-data.tsv。

上一轮友链卡片直接注入了中文源页，但生成页是手改的、没走 build；
这一轮补源码按钮必须 build，中文源页里的卡片文案就必须有 TSV 译文。
本脚本幂等：已存在的中文 key 不动。
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _friendlink_data import SITES, HEADING, SRC_BTN, SRC_ARIA

ROOT = os.getcwd()
path = os.path.join(ROOT, 'scripts', 'i18n-data.tsv')
s = open(path, encoding='utf-8').read()
keys = set(line.split('\t')[0] for line in s.split('\n') if '\t' in line)

# 待补条目：zh -> (en, ja, ko)
entries = {}
def add(zh, en, ja, ko):
    if zh and zh not in keys:
        entries[zh] = (en, ja, ko)

add(HEADING['zh'], HEADING['en'], HEADING['ja'], HEADING['ko'])
add(SRC_BTN['zh'] + ' ↗', SRC_BTN['en'] + ' ↗', SRC_BTN['ja'] + ' ↗', SRC_BTN['ko'] + ' ↗')
for site in SITES:
    add(site[2], site[4], site[6], site[8])   # name
    # desc：数据源用「—— 」前缀，卡片里也是这个前缀，原样入 TSV
    if site[3]:
        add(site[3], site[5], site[7], site[9])

if entries:
    if not s.endswith('\n'):
        s += '\n'
    for zh, (en, ja, ko) in entries.items():
        for v in (zh, en, ja, ko):
            assert '\t' not in v and '\n' not in v, repr(v)
        s += '%s\t%s\t%s\t%s\n' % (zh, en, ja, ko)
    open(path, 'w', encoding='utf-8', newline='\n').write(s)
    print('TSV added', len(entries), 'entries')
else:
    print('TSV already complete')
