"""Regenerate the hero and portrait cards. Requires Pillow for the portrait."""
from pathlib import Path
from html import escape
from PIL import Image, ImageDraw, ImageFilter, ImageOps

HERE = Path(__file__).resolve().parent
NAVY = '#0b1020'


def save(name, width, height, label, body, style=''):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
           f'viewBox="0 0 {width} {height}" role="img" aria-label="{escape(label)}">'
           f'<style>{style}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>{body}</svg>')
    (HERE / name).write_text(svg, encoding='utf-8')


def txt(x, y, s, size, color, family='Segoe UI,Arial,sans-serif', extra=''):
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
            f'fill="{color}" {extra}>{escape(s)}</text>')


def hero(name, mobile=False):
    w, h = (440, 295) if mobile else (1000, 310)
    defs = '''<defs>
      <linearGradient id="base" x2="1" y2="1"><stop stop-color="#0b1020"/><stop offset="1" stop-color="#171b38"/></linearGradient>
      <linearGradient id="name" x2="1" y2="0"><stop stop-color="#e3dcff"/><stop offset=".53" stop-color="#b39aff"/><stop offset="1" stop-color="#6ee7e0"/></linearGradient>
      <radialGradient id="glow"><stop stop-color="#8261e8" stop-opacity=".38"/><stop offset="1" stop-color="#8261e8" stop-opacity="0"/></radialGradient>
      <pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0V28" fill="none" stroke="#a99fe4" stroke-opacity=".13"/></pattern>
      </defs>'''
    body = defs + f'<rect width="{w}" height="{h}" rx="18" fill="url(#base)"/>'
    body += f'<ellipse cx="{w*.85}" cy="45" rx="{w*.35}" ry="140" fill="url(#glow)"/>'
    body += f'<rect width="{w}" height="{h}" rx="18" fill="url(#grid)"/><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="none" stroke="#38375e"/>'
    mono = 'Consolas,Menlo,monospace'
    body += txt(30 if mobile else 54, 48 if mobile else 61, '// hello world', 15, '#a99ae9', mono)
    body += txt(28 if mobile else 50, 100 if mobile else 130, 'Hi, I’m Rafsana' if mobile else 'Hi, I’m Rafsana Rahman', 38 if mobile else 48, 'url(#name)', extra='font-weight="700"')
    x, y = (30, 136) if mobile else (54, 180)
    body += txt(x, y, '› Software Engineering Student', 15 if mobile else 22, '#75e5d7', mono)
    if mobile:
        body += txt(30, 165, 'Aspiring Full-Stack Developer', 15, '#b7a9ed', mono)
        body += '<rect x="30" y="188" width="380" height="75" rx="10" fill="#11172b" stroke="#39365d"/>'
        body += txt(44, 215, 'const focus = ["Java", "Web"];', 14, '#c5b4ff', mono)
        body += txt(44, 239, '// learning and building', 13, '#73dfc9', mono)
    else:
        body += '<g class="cursor"><rect x="54" y="218" width="8" height="15" rx="1" fill="#6ee7d0"/></g>'
        body += txt(72, 230, 'Java · Web development · Full-stack learning', 15, '#a9b3d1', mono)
        body += '<rect x="650" y="64" width="298" height="186" rx="14" fill="#10172a" stroke="#464170"/>'
        for i, color in enumerate(['#ff7895', '#f6cb78', '#67dfbb']):
            body += f'<circle cx="{670+i*17}" cy="83" r="4.5" fill="{color}"/>'
        body += txt(856, 88, 'dev.js', 12, '#9b9ac3', mono)
        lines = [('const developer = {', '#c3a6ff'), ('  name: "Rafsana",', '#70e1d2'),
                 ('  role: "Student",', '#70e1d2'), ('  focus: "Java + Web",', '#70e1d2'),
                 ('  learning: true', '#f2bd83'), ('};', '#c3a6ff')]
        for i, (line, color) in enumerate(lines):
            body += txt(670, 115+i*21, line, 15, color, mono)
    save(name, w, h, 'Hi, I’m Rafsana, software engineering student', body,
         '.cursor{animation:blink 1.6s steps(1) infinite}@keyframes blink{50%{opacity:.2}}')


def portrait():
    im = Image.open(HERE / 'github-avatar.jpg').convert('RGB')
    # Crop the GitHub avatar and render it as colored terminal characters.
    im = ImageOps.fit(im, (400, 400))
    mask = Image.new('L', im.size, 0)
    ImageDraw.Draw(mask).polygon([(146,112),(169,103),(201,100),(229,110),(248,135),(254,166),
        (249,198),(238,225),(254,241),(293,259),(317,290),(343,399),(74,399),(86,350),
        (101,310),(123,273),(157,247),(145,220),(135,184),(136,146)], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(2)).resize((68, 54))
    im = im.resize((68, 54), Image.Resampling.LANCZOS)
    glyphs = ' .:-=+*#%@'
    out = []
    for y in range(54):
        for x in range(68):
            r,g,b = im.getpixel((x,y))
            a = mask.getpixel((x,y)) / 255
            if a < .17:
                continue
            lum = (.2126*r + .7152*g + .0722*b) * a
            idx = max(1, min(9, int(lum / 256 * 10)))
            char = escape(glyphs[idx])
            # Blend the photo's colors with the card palette.
            r,g,b = int(r*.78+30), int(g*.78+26), int(b*.78+40)
            out.append(f'<text x="{x*5.5:.1f}" y="{y*6.5+7:.1f}" fill="#{r:02x}{g:02x}{b:02x}">{char}</text>')
    return '<g font-family="Consolas,monospace" font-size="7" font-weight="700">' + ''.join(out) + '</g>'


def neofetch(name, mobile=False):
    w, h = (440, 710) if mobile else (1000, 410)
    body = f'<rect width="{w}" height="{h}" rx="16" fill="{NAVY}"/><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="16" fill="none" stroke="#38375e"/>'
    if mobile:
        body += '<g transform="translate(66 12) scale(1.02)">' + portrait() + '</g>'
        x,y,step = 24, 405, 29
    else:
        body += '<g transform="translate(25 27)">' + portrait() + '</g>'
        x,y,step = 420, 48, 31
    mono = 'Consolas,Menlo,monospace'
    body += txt(x, y, 'rafsanarahman-06@github', 19 if not mobile else 17, '#8de7ce', mono, 'font-weight="700"')
    rows = [('Role', 'Software Engineering Student'), ('Focus', 'Full-Stack Development'),
            ('Languages', 'Java, JavaScript, Python'), ('Frontend', 'React, Next.js, Tailwind CSS'),
            ('Backend', 'Express, MongoDB'), ('Desktop', 'Java Swing'), ('Tools', 'Git, GitHub'),
            ('Learning', 'Full-stack web development')]
    for i,(key,val) in enumerate(rows):
        yy = y + (i+1)*step
        if mobile:
            body += txt(x, yy, key + ':', 13, '#a99ae9', mono)
            body += txt(x+102, yy, val, 13, '#e2dcfa', mono)
        else:
            body += txt(x, yy, key + ':', 16, '#a99ae9', mono)
            body += txt(x+154, yy, val, 16, '#e2dcfa', mono)
    if not mobile:
        body += txt(x, y+9*step+10, '$', 18, '#70e1c0', mono)
    save(name, w, h, 'Rafsana’s GitHub avatar rendered in terminal characters with developer details', body)


def badge(name, label, icon):
    body = '<rect width="136" height="34" rx="8" fill="#171b32" stroke="#514779"/>'
    body += txt(13, 23, icon, 15, '#75e5d7', 'Consolas,monospace', 'font-weight="700"')
    body += txt(39, 23, label, 14, '#e4dcff', extra='font-weight="600"')
    save(name, 136, 34, label, body)


if __name__ == '__main__':
    hero('banner.svg')
    hero('banner-mobile.svg', True)
    neofetch('neofetch.svg')
    neofetch('neofetch-mobile.svg', True)
    badge('linkedin-badge.svg', 'LinkedIn', 'in')
    badge('github-badge.svg', 'GitHub', 'GH')
