#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""etc-fee-comparison 四语校验：字典覆盖、脚本动态文案、语言菜单、故障注入。"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGS = ['en', 'ja', 'ko']
ALL = ['zh'] + LANGS
HAN = re.compile(r'[\u4e00-\u9fff]')
PROTECT = re.compile(r'(<script\b[^>]*>[\s\S]*?</script>|<style\b[^>]*>[\s\S]*?</style>|<!--[\s\S]*?-->)', re.I)
MENU = re.compile(r'<nav class="i18n-bar"[\s\S]*?</nav>')
TEXT_RE = re.compile(r'>([^<>]*)<')
ATTR_RE = re.compile(r'\b([a-zA-Z-]+)="([^"]*)"')
ATTR_KEYS = {'title', 'alt', 'aria-label', 'placeholder', 'content', 'value', 'label'}
SITE = 'https://dujeongil-galaxy.github.io/etc-fee-comparison/'
HTML_LANG = {'zh': 'zh-CN', 'en': 'en', 'ja': 'ja', 'ko': 'ko'}
JA_IDENTITY = {'元', '年', '/年', '/月', '万元'}


def load_dict():
    out = {}
    with open(os.path.join(ROOT, 'scripts', 'i18n-data.tsv'), encoding='utf-8-sig') as f:
        for ln, line in enumerate(f, 1):
            line = line.rstrip('\n')
            if not line.strip():
                continue
            p = line.split('\t')
            if len(p) != 4 or not all(x.strip() for x in p):
                raise SystemExit('i18n-data.tsv:%d 格式错误' % ln)
            if p[0] in out:
                raise SystemExit('i18n-data.tsv:%d 重复 key %s' % (ln, p[0][:30]))
            out[p[0]] = dict(zip(LANGS, p[1:]))
    return out


def read_page(lang):
    path = os.path.join(ROOT, '' if lang == 'zh' else lang, 'index.html')
    return open(path, encoding='utf-8').read()


def clean(html):
    return MENU.sub('', PROTECT.sub('', html))


def visible(html):
    s = MENU.sub('', html)
    s = re.sub(r'<!--[\s\S]*?-->', '', s)
    return re.sub(r'/\*[\s\S]*?\*/', '', s)


def source_keys(html):
    keys = []
    seen = set()

    def add(k):
        k = k.strip()
        if k and HAN.search(k) and k not in seen:
            seen.add(k)
            keys.append(k)

    for t in TEXT_RE.findall(clean(html)):
        add(t)
    for k, v in ATTR_RE.findall(clean(html)):
        if k in ATTR_KEYS:
            add(v)
    for script in re.findall(r'<script\b[^>]*>([\s\S]*?)</script>', html, re.I):
        for lit in re.findall(r'["\']([^"\']*)["\']', script):
            add(lit)
    return keys


def verify(pages, d):
    bad = []

    def ok(name, cond):
        if not cond:
            bad.append(name)

    keys = source_keys(pages['zh'])
    ok('source key count', len(keys) > 480)
    for k in keys:
        ok('dict key: ' + k[:24], k in d)

    for lang in LANGS:
        html = pages[lang]
        vh = visible(html)
        ok(lang + ' html lang', '<html lang="%s">' % HTML_LANG[lang] in html)
        ok(lang + ' canonical', '<link rel="canonical" href="%s%s/">' % (SITE, lang) in html)
        ok(lang + ' hreflang', 'hreflang="%s"' % lang in html)
        ok(lang + ' language links', html.count('<nav class="i18n-bar"') == 1 and len(re.findall(r'<a href="[^"]+" lang="', html)) == 4)
        ok(lang + ' generated marker', 'Do not edit by hand' in html)
        for k in keys:
            if lang == 'ja' and k in JA_IDENTITY:
                continue
            ok(lang + ' untranslated: ' + k[:24], k not in vh)
            ok(lang + ' translated: ' + d[k][lang][:24], d[k][lang] in vh)

    ok('zh hreflang set', pages['zh'].count('rel="alternate" hreflang=') >= 5)
    ok('zh language menu', pages['zh'].count('<nav class="i18n-bar"') == 1)
    return bad


def main():
    d = load_dict()
    pages = {l: read_page(l) for l in ALL}
    failures = verify(pages, d)
    if failures:
        print('VERIFY FAIL (%d):' % len(failures))
        print('\n'.join(failures[:25]))
        raise SystemExit(1)
    print('VERIFY OK  %d keys / %d pages / %d source keys' % (len(d), len(ALL), len(source_keys(pages['zh']))))

    caught = 0
    missed = []

    def inject(name, mutate):
        nonlocal caught
        copy = dict(pages)
        mutate(copy)
        found = verify(copy, d)
        if found:
            caught += 1
            print('  INJECT OK  ' + name + '  -> ' + str(len(found)))
        else:
            missed.append(name)

    def edit(obj, lang, old, new):
        if old not in obj[lang]:
            raise SystemExit('injection target missing: ' + old[:40])
        obj[lang] = obj[lang].replace(old, new, 1)

    inject('en menu removed', lambda o: edit(o, 'en', '<nav class="i18n-bar"', '<nav class="x-bar"'))
    inject('ko hreflang removed', lambda o: edit(o, 'ko', 'hreflang="ko"', 'hreflang="xx"'))
    inject('en calculator label reverted', lambda o: edit(o, 'en', 'One-off payment', '一次性支出'))
    inject('ja generated marker removed', lambda o: edit(o, 'ja', 'Do not edit by hand', 'Hand edited'))
    inject('ko canonical removed', lambda o: edit(o, 'ko', '<link rel="canonical" href="%sko/">' % SITE, '<link rel="canonical" href="%sxx/">' % SITE))
    print('SELF-TEST %d/%d %s' % (caught, caught + len(missed), 'all injected faults detected' if not missed else 'MISSED: ' + ', '.join(missed)))
    if missed:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
