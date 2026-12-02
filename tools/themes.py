# Farebné témy pre @rodinny.cfo. Každý post si vyberie "theme" v JSON (predvolene "zelena").
THEMES = {
    "zelena": dict(dark="#1F5A48", bg="#F6EFE3", head="#1F5A48", accent="#EE7F55", light="#F6EFE3", sub="#F3C9B4", text="#22312C", line="#E3D9C8", foot="#BFD3CB"),
    "korálová": dict(dark="#D9603B", bg="#FFF1EA", head="#7A2E16", accent="#D9603B", light="#FFF6F1", sub="#FFE0D1", text="#3A231B", line="#F3D6C8", foot="#FFE0D1"),
    "modrá": dict(dark="#1E3A5F", bg="#EEF3F8", head="#1E3A5F", accent="#E9A23B", light="#F4F7FB", sub="#F6D29A", text="#1E2A38", line="#D5DFEA", foot="#B9C8DB"),
    "slivková": dict(dark="#4B2E4F", bg="#F7EEF3", head="#4B2E4F", accent="#E07A7A", light="#FBF4F8", sub="#F2C2C2", text="#2E2230", line="#EAD7E2", foot="#D6C0D8"),
    "horčicová": dict(dark="#F2B544", bg="#FFF8E6", head="#2B2B2B", accent="#1F5A48", light="#2B2B2B", sub="#3D3D3D", text="#2B2B2B", line="#F1E3BC", foot="#5A4A1E"),
}
def theme_css(name):
    name = name or "zelena"
    t = THEMES.get(name, THEMES["zelena"])
    cover_kicker = t['accent'] if name == 'zelena' else t['sub']
    flip = name == 'horčicová' or t['accent'] == t['dark']
    return f"""
body{{background:{t['bg']};color:{t['text']}}}
.cover,.cta{{background:{t['dark']};color:{t['light']}}}
.cover h1,.cta h2,.cta p{{color:{t['light']}}}
.cover .sub{{color:{t['sub']}}}
.kicker,.num{{color:{t['accent']}}}
.cover .kicker,.cta .kicker{{color:{cover_kicker}}}
h2,.row b{{color:{t['head']}}}
li:before,.pill{{background:{t['accent']}}}
.cta .pill{{background:{t['light'] if flip else t['accent']};color:{t['dark'] if flip else '#fff'}}}
.row{{border-bottom-color:{t['line']}}}
.cover .foot,.cta .foot{{color:{t['foot']}}}
"""
