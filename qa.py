#!/usr/bin/env python3
"""Portfolio QA. Run before every handoff: python3 qa.py"""
import re, sys, json
h = open('index.html').read()
fail = []
# content rules
if '\u2014' in h or '\u2013' in h: fail.append('em/en dash found')
for w in ['storytelling','passionate','results-driven','results driven','creative thinker',
          'growth hacker','digital ninja','content engine','captured eyes','lorem','learnovate']:
    # allow banned strings only inside hrefs (published URL slugs are real)
    stripped = re.sub(r'href="[^"]*"','',h.lower())
    if w in stripped: fail.append(f'banned word in copy: {w}')
if h.count('<div') != h.count('</div>'): fail.append('unbalanced divs')
if 'data:image/jpeg;base64' not in h: fail.append('embedded cover art missing')

from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch()
    for w in (1280, 1024, 768, 414, 390):
        pg = b.new_page(viewport={'width': w, 'height': 900})
        pg.goto('file://' + __file__.replace('qa.py','index.html')); pg.wait_for_timeout(700)
        pg.evaluate("document.querySelectorAll('.reveal').forEach(e=>e.classList.add('in'))")
        r = pg.evaluate("""()=>({
          brokenAnchors:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.querySelector(a.getAttribute('href'))).length,
          h1:document.querySelectorAll('h1').length,
          cards:document.querySelectorAll('.card').length,
          liveCovers:[...document.querySelectorAll('a.cover')].every(a=>a.href.startsWith('http')),
          overflow:document.documentElement.scrollWidth>document.documentElement.clientWidth,
          h1Wraps:document.querySelector('.hero h1').getBoundingClientRect().height >
                  parseFloat(getComputedStyle(document.querySelector('.hero h1')).fontSize)*1.4,
          paper:getComputedStyle(document.querySelector('#notes')).backgroundColor==='rgb(239, 233, 223)'
        })""")
        if r['brokenAnchors']: fail.append(f'{w}px: broken anchors')
        if r['h1'] != 1: fail.append(f'{w}px: h1 count {r["h1"]}')
        if r['cards'] != 10: fail.append(f'{w}px: card count {r["cards"]}')
        if not r['liveCovers']: fail.append(f'{w}px: cover without live URL')
        if r['overflow']: fail.append(f'{w}px: horizontal overflow')
        if w >= 768 and r['h1Wraps']: fail.append(f'{w}px: hero h1 wraps')
        if not r['paper']: fail.append(f'{w}px: paper room not rendering')
        pg.close()
    # screenshots for visual review
    pg = b.new_page(viewport={'width': 1280, 'height': 900})
    pg.goto('file://' + __file__.replace('qa.py','index.html')); pg.wait_for_timeout(800)
    pg.evaluate("document.querySelectorAll('.reveal').forEach(e=>e.classList.add('in'))")
    for i, sel in enumerate(['header.hero','#beliefs','#work','#thinking','#journey','#notes','#connect']):
        pg.eval_on_selector(sel, "e=>e.scrollIntoView()"); pg.wait_for_timeout(350)
        pg.screenshot(path=f'qa_{i}_{sel.strip("#").replace(".","")}.png')
    b.close()
print(json.dumps({'PASS': not fail, 'failures': fail}, indent=1))
sys.exit(1 if fail else 0)
