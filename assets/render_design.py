"""Generate the profile artwork. Run locally with Python and Pillow installed."""
from pathlib import Path
from html import escape
import math
import re
import base64
from io import BytesIO
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
NAVY = '#0b1020'
PANEL = '#11182a'
LINE = '#303956'
INK = '#e8e7ff'
MUTED = '#a5b2d0'
PURPLE = '#a88bfa'
TEAL = '#64e5d0'
MONO = 'Consolas,Menlo,monospace'
SANS = 'Segoe UI,Arial,sans-serif'


def text(x, y, value, size, color=INK, font=SANS, extra=''):
    return (f'<text x="{x}" y="{y}" fill="{color}" font-family="{font}" '
            f'font-size="{size}" {extra}>{escape(str(value))}</text>')


def save(name, w, h, title, body, defs='', css=''):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
           f'viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}">'
           f'<title>{escape(title)}</title><defs>{defs}</defs><style>{css}'
           '@media(prefers-reduced-motion:reduce){*{animation:none!important}}</style>'
           f'{body}</svg>')
    (HERE / name).write_text(svg, encoding='utf-8')


def hero(name, mobile=False):
    w, h = (440, 330) if mobile else (1000, 310)
    defs = '''
      <linearGradient id="base" x2="1" y2="1"><stop stop-color="#0a1020"/><stop offset="1" stop-color="#181b39"/></linearGradient>
      <linearGradient id="title" x2="1" y2="0"><stop stop-color="#e0e3ff"/><stop offset=".5" stop-color="#b89cff"/><stop offset="1" stop-color="#6fe6db"/></linearGradient>
      <radialGradient id="violet"><stop stop-color="#8864ef" stop-opacity=".47"/><stop offset="1" stop-color="#8864ef" stop-opacity="0"/></radialGradient>
      <radialGradient id="cyan"><stop stop-color="#33b7c7" stop-opacity=".30"/><stop offset="1" stop-color="#33b7c7" stop-opacity="0"/></radialGradient>
      <pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0V28" fill="none" stroke="#a5a1df" stroke-opacity=".16"/></pattern>
    '''
    b = f'<rect width="{w}" height="{h}" rx="18" fill="url(#base)"/>'
    b += f'<ellipse cx="{w*.16}" cy="{h*.94}" rx="{w*.37}" ry="160" fill="url(#violet)"/>'
    b += f'<ellipse cx="{w*.87}" cy="30" rx="{w*.31}" ry="155" fill="url(#cyan)"/>'
    b += f'<rect width="{w}" height="{h}" rx="18" fill="url(#grid)"/><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="none" stroke="{LINE}"/>'
    x = 28 if mobile else 55
    b += text(x, 48 if mobile else 61, '// hello world', 15, PURPLE, MONO)
    b += text(x-3, 101 if mobile else 130, 'Hi, I’m Rafsana' if mobile else 'Hi, I’m Rafsana Rahman',
              39 if mobile else 49, 'url(#title)', SANS, 'font-weight="700"')
    y = 144 if mobile else 184
    b += text(x, y, '›', 26, TEAL, MONO, 'font-weight="700"')
    roles = ['Software Engineering Student', 'Aspiring Full-Stack Developer', 'Java & Web Developer']
    for i, role in enumerate(roles):
        b += f'<g class="role r{i}">' + text(x+25, y, role, 15 if mobile else 21, '#87dfed', MONO) + '</g>'
    b += text(x, 180 if mobile else 258, 'github.com/rafsanarahman-06', 12 if mobile else 14, MUTED, MONO)
    if mobile:
        px, py, pw, ph = 28, 202, 384, 105
        lines = ['const dev = {', '  focus: "Java + Web",', '  learning: true', '};']
        fs, lineh, tx, ty = 13, 19, 43, 233
    else:
        px, py, pw, ph = 668, 55, 280, 197
        lines = ['const developer = {', '  name: "Rafsana",', '  role: "SE student",', '  focus: "Java + Web",', '  learning: true', '};']
        fs, lineh, tx, ty = 15, 23, 687, 113
    b += f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="13" fill="#11182a" stroke="#3c4768"/>'
    for i, c in enumerate(['#ff7898', '#f2c478', '#6cdeb3']):
        b += f'<circle cx="{px+18+i*16}" cy="{py+17}" r="4.5" fill="{c}"/>'
    b += text(px+pw-50, py+22, 'dev.js', 11, MUTED, MONO)
    for i, line in enumerate(lines):
        b += text(tx, ty+i*lineh, line, fs, [PURPLE, TEAL, TEAL, '#f4bd86', TEAL, PURPLE][i], MONO)
    css = ('.role{opacity:0;animation:roles 15s infinite}.r0{opacity:1}.r1{animation-delay:5s}.r2{animation-delay:10s}'
           '@keyframes roles{0%,28%{opacity:1}33%,100%{opacity:0}}'
           '@media(prefers-reduced-motion:reduce){.r0{opacity:1}.r1,.r2{opacity:0}}')
    save(name, w, h, 'Hi, I’m Rafsana Rahman — Software Engineering Student', b, defs, css)


def portrait_art():
    # Fit the supplied artwork without applying a second character filter.
    im = Image.open(HERE / 'avatar.png').convert('RGBA')
    im.thumbnail((700, 800), Image.Resampling.LANCZOS)
    buffer = BytesIO()
    im.save(buffer, format='PNG', optimize=True)
    data = base64.b64encode(buffer.getvalue()).decode('ascii')
    return (f'<image x="14" y="0" width="350" height="422" '
            f'preserveAspectRatio="xMidYMid meet" href="data:image/png;base64,{data}"/>')


def card(name, mobile=False, repos='14', contributions='72'):
    w,h = (440, 710) if mobile else (1000, 470)
    b = f'<rect width="{w}" height="{h}" rx="16" fill="{NAVY}"/><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="16" fill="none" stroke="{LINE}"/>'
    if mobile:
        b += '<g transform="translate(43 8)">' + portrait_art() + '</g>'
        x,y,step,labelw = 23, 427, 23, 105
    else:
        b += '<g transform="translate(24 23)">' + portrait_art() + '</g>'
        b += f'<path d="M405 24v422" stroke="{LINE}" stroke-dasharray="3 6"/>'
        x,y,step,labelw = 432, 44, 34, 157
    b += text(x,y,'rafsanarahman-06@github',17 if mobile else 20,TEAL,MONO,'font-weight="700"')
    rows = [('Name','Rafsana Rahman'),('Role','Software Engineering Student'),
            ('Focus','Full-Stack Development'),('Languages','Java, JavaScript, Python'),
            ('Frontend','React, Next.js, Tailwind CSS'),('Backend','Express, MongoDB'),
            ('Desktop','Java Swing'),('Tools','Git, GitHub')]
    for i,(key,val) in enumerate(rows):
        yy = y+(i+1)*step+3
        b += text(x,yy,key+':',12 if mobile else 15,PURPLE,MONO)
        b += text(x+labelw,yy,val,12 if mobile else 15,INK,MONO)
    yy = y+9*step+4
    b += text(x,yy,'GitHub stats',13 if mobile else 15,TEAL,MONO,'font-weight="700"')
    b += '<!-- STATS_START -->'
    b += text(x,yy+step,'Public repos: '+str(repos),12 if mobile else 15,MUTED,MONO)
    b += text(x,yy+2*step,'Contributions / year: '+str(contributions),12 if mobile else 15,INK,MONO)
    b += '<!-- STATS_END -->'
    save(name,w,h,'Rafsana Rahman portrait and developer profile',b)


def badge(name, label, icon, color):
    b = f'<rect width="150" height="34" rx="8" fill="{PANEL}"/><rect x=".5" y=".5" width="149" height="33" rx="8" fill="none" stroke="{LINE}"/>'
    b += text(12,23,icon,15,color,MONO,'font-weight="700"')
    b += text(43,23,label,14,INK,SANS,'font-weight="600"')
    save(name,150,34,label,b)


def orbit(mobile=False):
    w,h = (440, 470) if mobile else (1000, 550)
    cx,cy = (220, 229) if mobile else (530, 274)
    inner,outer,core = (88, 154, 31) if mobile else (139, 220, 49)
    colors = {
        'React':'#62d9ff', 'Next.js':'#d4c6ff', 'JavaScript':'#f8cf63',
        'Express':'#a4edbb', 'Tailwind':'#5ce4ef', 'Java':'#f69b75',
        'Python':'#f5cc68', 'MongoDB':'#78dc91', 'HTML':'#ff916c',
        'CSS':'#80b7ff', 'Git':'#ff927d', 'GitHub':'#d7caff'
    }
    defs = '''
      <linearGradient id="bg" x2="1" y2="1"><stop stop-color="#0b1020"/><stop offset="1" stop-color="#13192f"/></linearGradient>
      <radialGradient id="halo"><stop stop-color="#b69aff" stop-opacity=".85"/><stop offset=".42" stop-color="#9479ff" stop-opacity=".48"/><stop offset="1" stop-color="#785aff" stop-opacity="0"/></radialGradient>
      <linearGradient id="core" x2="1" y2="1"><stop stop-color="#384773"/><stop offset="1" stop-color="#202849"/></linearGradient>
      <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#9ca9ef" stroke-opacity=".07"/></pattern>
    '''
    for i,c in enumerate(colors.values()):
        defs += f'<radialGradient id="glow{i}"><stop stop-color="{c}" stop-opacity=".40"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
    b = f'<rect width="{w}" height="{h}" rx="18" fill="url(#bg)"/>'
    b += f'<rect width="{w}" height="{h}" rx="18" fill="url(#grid)"/><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="none" stroke="{LINE}"/>'
    b += text(22 if mobile else 34, 34 if mobile else 44, '// tech stack in orbit', 12 if mobile else 17, MUTED, MONO)
    b += f'<g transform="translate({cx} {cy})">'
    b += f'<circle r="{core*2.35:.1f}" fill="url(#halo)"/>'
    for radius,duration,direction,names in [
        (inner, 32, 1, ['React','Next.js','JavaScript','Express','Tailwind']),
        (outer, 48, -1, ['Java','Python','MongoDB','HTML','CSS','Git','GitHub'])]:
        b += f'<circle r="{radius}" fill="none" stroke="#a595e8" stroke-opacity=".48" stroke-width="1.4" stroke-dasharray="2 7" stroke-linecap="round"/>'
        b += f'<g><animateTransform attributeName="transform" type="rotate" from="0" to="{direction*360}" dur="{duration}s" repeatCount="indefinite"/>'
        for i,n in enumerate(names):
            angle = 2*math.pi*i/len(names)-math.pi/2
            x,y = radius*math.cos(angle),radius*math.sin(angle)
            c = colors[n]
            index = list(colors).index(n)
            fs = 10 if mobile else 15
            width = max(52 if mobile else 74, len(n)*(6.2 if mobile else 9.0)+(23 if mobile else 33))
            height = 23 if mobile else 32
            b += f'<g transform="translate({x:.2f} {y:.2f})"><g><animateTransform attributeName="transform" type="rotate" from="0" to="{-direction*360}" dur="{duration}s" repeatCount="indefinite"/>'
            b += f'<ellipse rx="{width*.72:.1f}" ry="{height*1.05:.1f}" fill="url(#glow{index})"/>'
            b += f'<rect x="{-width/2:.1f}" y="{-height/2:.1f}" width="{width:.1f}" height="{height}" rx="{height/2:.1f}" fill="#18223b" stroke="{c}" stroke-width="1.6"/>'
            b += f'<circle cx="{-width/2+(9 if mobile else 13):.1f}" cy="0" r="{3 if mobile else 4}" fill="{c}"/>'
            b += text(4 if mobile else 6, 3.5 if mobile else 5, n, fs, '#f2f1ff', MONO, 'text-anchor="middle" font-weight="700"')
            b += '</g></g>'
        b += '</g>'
    b += f'<circle r="{core+4}" fill="none" stroke="#a99aff" stroke-opacity=".40" stroke-width="2"/>'
    b += f'<circle r="{core}" fill="url(#core)" stroke="#d5caff" stroke-width="2"/>'
    b += text(0, 7 if mobile else 10, 'SANA', 20 if mobile else 30, '#f1eeff', SANS, 'text-anchor="middle" font-weight="800"')
    b += '</g>'
    caption = 'Inner: development · Outer: languages & tools' if mobile else 'Inner: web development  ·  Outer: languages, data & tools'
    b += text(22 if mobile else 34, h-20 if mobile else h-29, caption, 10 if mobile else 14, MUTED, MONO)
    save('orbit-mobile.svg' if mobile else 'orbit.svg',w,h,'SANA technology orbit',b,defs)


if __name__ == '__main__':
    stats = (HERE / 'stats.svg').read_text(encoding='utf-8')
    match = re.search(r'([\d,]+) public repositories, ([\d,]+) contributions', stats)
    repos, contributions = match.groups() if match else ('0', '0')
    hero('banner.svg')
    hero('banner-mobile.svg', True)
    card('neofetch.svg', repos=repos, contributions=contributions)
    card('neofetch-mobile.svg', True, repos=repos, contributions=contributions)
    badge('linkedin-badge.svg','LinkedIn','in', '#71b9ff')
    badge('github-badge.svg','GitHub','GH', TEAL)
    badge('email-badge.svg','Email','@', '#ff9fba')
    orbit()
    orbit(True)
