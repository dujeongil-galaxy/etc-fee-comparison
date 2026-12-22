#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""etc-fee-comparison 四语静态页构建器。

中文 index.html 是唯一文案源；scripts/i18n-data.tsv 是「中文原文 -> en/ja/ko」字典。
  python scripts/i18n_build.py --inject   幂等注入语言菜单 / hreflang
  python scripts/i18n_build.py            生成 en/ ja/ ko/ 三张完整静态页
计算器脚本内的动态文案同样按字典逐字替换。
"""
import html as htmllib
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'scripts', 'i18n-data.tsv')
LANGS = ['en', 'ja', 'ko']
ORDER = ['zh', 'en', 'ja', 'ko']
HTML_LANG = {'zh': 'zh-CN', 'en': 'en', 'ja': 'ja', 'ko': 'ko'}
OG_LOCALE = {'en': 'en_US', 'ja': 'ja_JP', 'ko': 'ko_KR'}
SITE = 'https://dujeongil-galaxy.github.io/etc-fee-comparison/'
ATTR_KEYS = {'title', 'alt', 'aria-label', 'placeholder', 'content', 'value', 'label'}
HAN = re.compile(r'[\u4e00-\u9fff]')
MENU_RE = re.compile(r'<nav class="i18n-bar"[\s\S]*?</nav>')
PROTECT = re.compile(r'(<script\b[^>]*>[\s\S]*?</script>|<style\b[^>]*>[\s\S]*?</style>|<!--[\s\S]*?-->)', re.I)
TEXT_RE = re.compile(r'>([^<>]*)<')
ATTR_RE = re.compile(r'\b([a-zA-Z-]+)="([^"]*)"')
MISSING = set()

CSS = """  /* i18n-bar: 四语切换（注入生成器管理，勿手改） */
  .i18n-bar{border-bottom:1px solid var(--line);background:var(--panel);font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif}
  .i18n-bar__inner{max-width:var(--maxw);margin:0 auto;padding:10px 18px;display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
  .i18n-bar__label{display:inline-flex;align-items:center;gap:7px;color:var(--faint);font-size:.76rem;font-weight:700;letter-spacing:.08em}
  .i18n-bar__label svg{width:15px;height:15px;flex:none;stroke:currentColor;fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
  .i18n-bar__links{display:inline-flex;align-items:center;gap:3px;padding:3px;background:var(--panel-2);border:1px solid var(--line);border-radius:999px}
  .i18n-bar a{display:inline-flex;align-items:center;justify-content:center;min-height:30px;padding:4px 12px;border:1px solid transparent;border-radius:999px;background:transparent;color:var(--muted);font-size:.8rem;font-weight:600;line-height:1.4;text-decoration:none;white-space:nowrap;transition:background .15s ease,color .15s ease,border-color .15s ease,box-shadow .15s ease}
  .i18n-bar a:hover{border-bottom-color:transparent;background:var(--green-bg);color:var(--accent)}
  .i18n-bar a:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
  .i18n-bar a.on{background:var(--panel);border-color:var(--line);color:var(--accent);box-shadow:0 1px 3px rgba(0,0,0,.08)}
  .i18n-bar a.on::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--accent);margin-right:6px;flex:none}
  @media (max-width:520px){
    .i18n-bar__inner{padding:8px 14px;gap:8px}
    .i18n-bar__label{font-size:.72rem}
    .i18n-bar__links{width:100%;justify-content:space-between}
    .i18n-bar a{flex:1;padding:5px 6px;font-size:.78rem}
  }
  /* /i18n-bar */
"""
CSS_HEAD = '/* i18n-bar:'
CSS_END = '/* /i18n-bar */'


def load_dict():
    out = {}
    with open(DATA, encoding='utf-8-sig') as f:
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


def menu_html(lang, prefix=''):
    links = []
    for code in ORDER:
        href = (prefix or '') + ('' if code == 'zh' else code + '/')
        cur = ' class="on" aria-current="page"' if code == lang else ''
        label = {'zh': '中文', 'en': 'EN', 'ja': '日本語', 'ko': '한국어'}[code]
        links.append('<a href="%s" lang="%s"%s>%s</a>' % (href, code, cur, label))
    caption = {'zh': '语言', 'en': 'Language', 'ja': '言語', 'ko': '언어'}[lang]
    globe = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a15 15 0 0 1 0 18M12 3a15 15 0 0 0 0 18"/></svg>'
    return ('<nav class="i18n-bar" aria-label="Language / 语言">\n'
            '  <div class="i18n-bar__inner">\n'
            '    <span class="i18n-bar__label">' + globe + caption + '</span>\n'
            '    <div class="i18n-bar__links">\n      ' + '\n      '.join(links) + '\n    </div>\n'
            '  </div>\n'
            '</nav>')


def hreflang_lines():
    out = []
    for code in ORDER:
        tag = {'zh': 'zh-Hans', 'en': 'en', 'ja': 'ja', 'ko': 'ko'}[code]
        url = SITE + ('' if code == 'zh' else code + '/')
        out.append('<link rel="alternate" hreflang="%s" href="%s">' % (tag, url))
    out.append('<link rel="alternate" hreflang="x-default" href="%s">' % SITE)
    return '\n'.join(out)


def esc_text(v):
    return v.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def esc_attr(v):
    return htmllib.escape(v, quote=True)


def protect(html):
    blocks = []
    html = MENU_RE.sub(lambda m: '\x00I18NMENU\x00', html, count=1)

    def stash(m):
        blocks.append(m.group(0))
        return '\x00BLK%d\x00' % (len(blocks) - 1)

    return PROTECT.sub(stash, html), blocks


def translate_plain(html, d, lang):
    def tr_text(m):
        t = m.group(1)
        k = t.strip()
        if not k or '\x00BLK' in k or not HAN.search(k):
            return m.group(0)
        if k not in d:
            MISSING.add(k)
            return m.group(0)
        lead = t[:len(t) - len(t.lstrip())]
        trail = t[len(t.rstrip()):]
        return '>' + lead + esc_text(d[k][lang]) + trail + '<'

    def tr_attr(m):
        name, val = m.group(1), m.group(2)
        if name not in ATTR_KEYS:
            return m.group(0)
        k = val.strip()
        if not k or not HAN.search(k):
            return m.group(0)
        if k not in d:
            MISSING.add(k)
            return m.group(0)
        return '%s="%s"' % (name, esc_attr(d[k][lang]))

    return ATTR_RE.sub(tr_attr, TEXT_RE.sub(tr_text, html))


def restore(html, blocks, d, lang):
    for i, block in enumerate(blocks):
        rep = block
        if block.lower().startswith('<script'):
            slots = []
            for k in sorted(d, key=len, reverse=True):
                if k in rep:
                    v = d[k][lang]
                    if "'" in v or '"' in v:
                        raise SystemExit('脚本内译文含引号，会破坏 JS: ' + k[:40])
                    slots.append(v)
                    rep = rep.replace(k, '\x00T%d\x00' % (len(slots) - 1))
            for n, v in enumerate(slots):
                rep = rep.replace('\x00T%d\x00' % n, v)
        html = html.replace('\x00BLK%d\x00' % i, rep)
    return html


def upsert(out, pattern, tag):
    new, n = re.subn(pattern, lambda _m: tag, out, count=1)
    if n:
        return new
    if '</head>' not in out:
        raise SystemExit('页面缺 </head>')
    return out.replace('</head>', tag + '\n</head>', 1)


def build_page(src, lang, d):
    global MISSING
    MISSING = set()
    out, blocks = protect(src)
    out = translate_plain(out, d, lang)
    out = restore(out, blocks, d, lang)
    if MISSING:
        raise SystemExit('%s 未翻译 %d 条: %s' % (lang, len(MISSING), sorted(MISSING)[:5]))
    out = out.replace('\x00I18NMENU\x00', menu_html(lang, '../'))
    out = out.replace('<html lang="zh-CN">', '<html lang="%s">' % HTML_LANG[lang])
    url = SITE + lang + '/'
    out = upsert(out, r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % url)
    out = upsert(out, r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % url)
    out = upsert(out, r'<meta property="og:locale" content="[^"]*">', '<meta property="og:locale" content="%s">' % OG_LOCALE[lang])
    return '<!DOCTYPE html>\n<!-- Generated by scripts/i18n_build.py. Do not edit by hand. -->\n' + out.split('<!DOCTYPE html>\n', 1)[-1]


def upgrade_css(src):
    if CSS_HEAD not in src:
        return src.replace('</style>', CSS + '</style>', 1)
    pos = src.find(CSS_HEAD)
    start = src.rfind('\n', 0, pos) + 1
    end = src.find(CSS_END, pos)
    if end < 0:
        raise SystemExit('CSS 块边界找不到')
    return src[:start] + CSS + src[src.find('\n', end) + 1:]


def inject_sources():
    path = os.path.join(ROOT, 'index.html')
    src = open(path, encoding='utf-8').read()
    orig = src
    src = upgrade_css(src)
    if 'hreflang="zh-Hans"' not in src:
        m = re.search(r'(<meta name="viewport"[^>]*>\n)', src)
        if not m:
            raise SystemExit('缺 viewport meta')
        src = src[:m.end()] + hreflang_lines() + '\n' + src[m.end():]
    menu = menu_html('zh', '')
    if MENU_RE.search(src):
        src = MENU_RE.sub(lambda _m: menu, src, count=1)
    else:
        m = re.search(r'(<header class="hero">)', src)
        if not m:
            raise SystemExit('找不到菜单插入点')
        src = src[:m.start()] + menu + '\n' + src[m.start():]
    if src != orig:
        open(path, 'w', encoding='utf-8', newline='\n').write(src)
        print('inject  index.html')


def build_all():
    d = load_dict()
    for lang in LANGS:
        outdir = os.path.join(ROOT, lang)
        os.makedirs(outdir, exist_ok=True)
        src = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
        out = build_page(src, lang, d)
        with open(os.path.join(outdir, 'index.html'), 'w', encoding='utf-8', newline='\n') as f:
            f.write(out)
        print('%s/index.html  %d bytes' % (lang, len(out.encode('utf-8'))))
    print('built %d pages from %d dictionary entries' % (len(LANGS), len(d)))


if __name__ == '__main__':
    if '--inject' in sys.argv:
        inject_sources()
    else:
        build_all()
