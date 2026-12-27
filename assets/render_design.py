"""Generate the profile artwork. Run locally with Python and Pillow installed."""
from pathlib import Path
from html import escape
import math
import re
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
    # The supplied portrait is sampled into colored terminal characters.
    im = Image.open(HERE / 'avatar.png').convert('RGB')
    w,h = im.size
    sx,sy = w/400, h/400
    mask = Image.new('L', im.size)
    outline = [(146,112),(169,103),(201,100),(229,110),(248,135),(254,166),
               (249,198),(238,225),(254,241),(293,259),(317,290),(343,399),
               (74,399),(86,350),(101,310),(123,273),(157,247),(145,220),(135,184),(136,146)]
    ImageDraw.Draw(mask).polygon([(int(x*sx),int(y*sy)) for x,y in outline], fill=255)
    box = (int(70*sx), int(98*sy), int(345*sx), h)
    im = im.crop(box).resize((130, 96), Image.Resampling.LANCZOS)
    mask = mask.crop(box).filter(ImageFilter.GaussianBlur(1)).resize((130,96), Image.Resampling.LANCZOS)
    ramp = ' .:-=+*#%@'
    out = ['<g font-family="Consolas,Menlo,monospace" font-size="4.6" font-weight="700">']
    for y in range(96):
        out.append(f'<text x="0" y="{5+y*4.35:.2f}" xml:space="preserve">')
        for x in range(130):
            a = mask.getpixel((x,y))/255
            if a < .2:
                continue
            r,g,b = im.getpixel((x,y))
            lum = (.2126*r + .7152*g + .0722*b) * a
            c = ramp[min(9, max(1, int(lum/256*10)))]
            # Preserve warm skin tones and cool the shadows to match the palette.
            r,g,b = min(255,int(r*.86+17)), min(255,int(g*.86+15)), min(255,int(b*.86+29))
            out.append(f'<tspan x="{x*2.76:.2f}" fill="#{r:02x}{g:02x}{b:02x}">{escape(c)}</tspan>')
        out.append('</text>')
    return ''.join(out) + '</g>'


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


def orbit():
    b = f'<rect width="520" height="520" rx="20" fill="{NAVY}"/><g transform="translate(260 260)">'
    b += f'<circle r="45" fill="#242141" stroke="{PURPLE}" stroke-width="2"/>'
    b += text(0,7,'</>',23,TEAL,MONO,'text-anchor="middle" font-weight="700"')
    for radius, duration, direction, color, names in [
        (105, 50, 1, TEAL, ['Java','React','Next.js','JavaScript']),
        (204, 75, -1, PURPLE, ['Express','MongoDB','Tailwind','HTML','CSS','Python','Git'])]:
        b += f'<circle r="{radius}" fill="none" stroke="{color}" stroke-opacity=".38" stroke-dasharray="4 6"/>'
        b += '<g>' + f'<animateTransform attributeName="transform" type="rotate" from="0" to="{direction*360}" dur="{duration}s" repeatCount="indefinite"/>'
        for i,n in enumerate(names):
            a = 2*math.pi*i/len(names)-math.pi/2
            x,y = radius*math.cos(a),radius*math.sin(a)
            b += f'<g transform="translate({x:.2f} {y:.2f})"><g><animateTransform attributeName="transform" type="rotate" from="0" to="{-direction*360}" dur="{duration}s" repeatCount="indefinite"/>'
            b += f'<rect x="-42" y="-16" width="84" height="32" rx="15" fill="{PANEL}" stroke="{color}"/>'
            b += text(0,5,n,13,INK,SANS,'text-anchor="middle" font-weight="600"') + '</g></g>'
        b += '</g>'
    b += '</g>'
    save('orbit.svg',520,520,'Animated technology orbit',b)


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
