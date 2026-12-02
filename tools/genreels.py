# Reels 1080x1920 zo slajdov: python3 genreels.py reels.json OUTDIR
import json, subprocess, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from common import CSS as BASE, LOGO_SRC
from themes import theme_css
CSS = BASE.replace('height:1350px','height:1920px').replace('padding:110px 96px 150px','padding:260px 96px 420px') + ".foot{bottom:300px}.cover h1{font-size:104px}"
def page(body, cls, theme):
    foot = f'<div class="foot"><span><img src="{LOGO_SRC}">@rodinny.cfo</span><span></span></div>'
    return f"<html><head><meta charset='utf-8'><style>{CSS}{theme_css(theme)}</style></head><body class='{cls}'><div class='wrap'>{body}</div>{foot}</body></html>"
reels = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width':1080,'height':1920})
    for r in reels:
        imgs = []
        for i, s in enumerate(r['slides'], 1):
            pg.set_content(page(s['html'], s.get('cls',''), r.get('theme'))); pg.wait_for_timeout(120)
            f = f"{out}/{r['id']}-{i}.png"; pg.screenshot(path=f); imgs.append(f)
        durs = [r.get('cover',2.5)] + [3.5]*(len(imgs)-2) + [3.0]
        args = []
        for f, d in zip(imgs, durs): args += ['-loop','1','-t',str(d+0.4),'-i',f]
        fc=''; prev='[0:v]'; off=0
        for k in range(1, len(imgs)):
            off += durs[k-1]; o=f'[v{k}]'
            fc += f'{prev}[{k}:v]xfade=transition=fade:duration=0.4:offset={off:.2f}{o};'; prev=o
        total = sum(durs)+0.4
        fc += f'{prev}format=yuv420p,fps=30[outv]'
        subprocess.run(['ffmpeg','-y','-loglevel','error']+args+['-f','lavfi','-t',f'{total:.2f}','-i','anullsrc=r=44100:cl=stereo',
            '-filter_complex',fc,'-map','[outv]','-map',f'{len(imgs)}:a','-c:v','libx264','-preset','medium','-crf','20',
            '-c:a','aac','-shortest','-movflags','+faststart',f"{out}/{r['id']}.mp4"], check=True)
        print(r['id'], round(total,1), 's')
    b.close()
