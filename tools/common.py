import base64, os
HERE = os.path.dirname(os.path.abspath(__file__))
LOGO_SVG = base64.b64encode(open(os.path.join(HERE,'logo.svg'),'rb').read()).decode()
LOGO_SRC = f"data:image/svg+xml;base64,{LOGO_SVG}"
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;font-family:'Inter',sans-serif;position:relative;overflow:hidden}
.wrap{position:absolute;inset:0;padding:110px 96px 150px;display:flex;flex-direction:column;justify-content:center}
.cover h1{font-family:'Inter Display','Inter',sans-serif;font-weight:800;font-size:112px;line-height:1.02;letter-spacing:-2px}
.cover .sub{margin-top:44px;font-size:44px;font-weight:500}
.kicker{font-size:30px;font-weight:700;letter-spacing:3px;text-transform:uppercase;margin-bottom:28px}
.num{font-family:'Inter Display','Inter',sans-serif;font-weight:800;font-size:200px;line-height:.9;margin-bottom:24px}
h2{font-family:'Inter Display','Inter',sans-serif;font-weight:800;font-size:76px;line-height:1.08;letter-spacing:-1px}
p{margin-top:40px;font-size:44px;line-height:1.4;font-weight:450}
ul{margin-top:44px;list-style:none}
li{font-size:44px;line-height:1.35;margin:0 0 26px 0;padding-left:58px;position:relative}
li:before{content:'';position:absolute;left:0;top:18px;width:26px;height:26px;border-radius:50%}
.row{display:flex;justify-content:space-between;align-items:baseline;border-bottom:3px solid;padding:26px 0;font-size:48px}
.row b{font-family:'Inter Display','Inter',sans-serif;font-weight:800}
.pill{display:inline-block;margin-top:56px;color:#fff;font-weight:700;font-size:42px;padding:26px 44px;border-radius:999px}
.foot{position:absolute;left:96px;right:96px;bottom:64px;display:flex;justify-content:space-between;align-items:center;font-size:30px;font-weight:600;color:#7A7468}
.foot img{width:64px;height:64px;border-radius:50%;vertical-align:middle;margin-right:18px}
"""
