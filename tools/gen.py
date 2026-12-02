# Karusely 1080x1350: python3 gen.py posts.json OUTDIR
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from common import CSS, LOGO_SRC
from themes import theme_css
def page(body, cls, i, n, theme):
    foot = f'<div class="foot"><span><img src="{LOGO_SRC}">@rodinny.cfo</span><span>{i}/{n}</span></div>'
    return f"<html><head><meta charset='utf-8'><style>{CSS}{theme_css(theme)}</style></head><body class='{cls}'><div class='wrap'>{body}</div>{foot}</body></html>"
posts = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width':1080,'height':1350})
    for post in posts:
        n = len(post['slides'])
        for i, s in enumerate(post['slides'], 1):
            pg.set_content(page(s['html'], s.get('cls',''), i, n, post.get('theme'))); pg.wait_for_timeout(150)
            pg.screenshot(path=f"{out}/{post['id']}-{i}.png")
    b.close()
print('done')
