"""Builds banner, terminal and orbit SVGs (desktop + mobile). Edit the text here, then: python assets/build.py"""
import math, pathlib
OUT = pathlib.Path(__file__).parent
NAVY, PURPLE, TEAL, WHITE, MUTED = "#0b1026", "#8b5cf6", "#2dd4bf", "#f1f5f9", "#a5b0cf"
SANS = "-apple-system,Segoe UI,Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
STILL = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"

def save(name, w, h, label, css, body):
    (OUT / name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{label}"><style>{css}{STILL}</style><rect width="{w}" height="{h}" rx="14" fill="{NAVY}"/>{body}</svg>\n', encoding="utf-8")

def text(x, y, s, size, fill=WHITE, font=SANS, extra=""):
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{fill}" {extra}>{s}</text>'

def banner(name, w, h, big, small, lines):
    css = ".l{animation:d 9s ease-in-out infinite alternate}@keyframes d{to{transform:translateX(24px)}}"
    waves = "".join(f'<path class="l" style="animation-delay:-{i*2}s" d="M{-60} {h-24-i*14} C{w*.3} {h-90-i*14} {w*.6} {h+30-i*14} {w+60} {h-60-i*14}" fill="none" stroke="{c}" stroke-width="2" opacity=".55"/>' for i, c in enumerate([TEAL, PURPLE, PURPLE]))
    y = h * .34
    body = waves + text(32, y, "Rafsana Rahman", big, extra='font-weight="700"')
    body += "".join(text(32, y + small * 2 + i * small * 1.5, s, small, MUTED) for i, s in enumerate(lines))
    save(name, w, h, "Rafsana Rahman, software engineering student and full-stack developer in progress", css, body)

banner("banner.svg", 900, 240, 56, 22, ["Software engineering student, full-stack developer in progress"])
banner("banner-mobile.svg", 420, 240, 42, 18, ["Software engineering student", "Full-stack developer in progress"])

ROWS = [("whoami", ["Rafsana Rahman"]), ("cat focus.txt", ["Full-stack web and Java apps"]),
        ("cat web.txt", ["React, Next.js, Express, MongoDB"]), ("ls projects/", ["BookNook  SkillSwapClub", "FitLog    BazarDor"])]
def terminal(name, w, size):
    css = ".c{animation:b 1.1s steps(1) infinite}@keyframes b{50%{opacity:0}}"
    body = "".join(f'<circle cx="{24+i*18}" cy="22" r="5" fill="{c}"/>' for i, c in enumerate([PURPLE, TEAL, MUTED]))
    y = 62
    for cmd, out in ROWS:
        body += text(24, y, "$ " + cmd, size, TEAL, MONO); y += size * 1.5
        for s in out:
            body += text(24, y, s, size, WHITE, MONO, 'xml:space="preserve"'); y += size * 1.5
        y += size * .7
    body += f'<rect class="c" x="24" y="{y-size}" width="{size*.6}" height="{size*1.1}" fill="{PURPLE}"/>'
    save(name, w, int(y + 24), "Terminal card: Rafsana Rahman, full-stack web and Java, projects BookNook, SkillSwapClub, FitLog, BazarDor", css, body)

terminal("terminal.svg", 900, 18)
terminal("terminal-mobile.svg", 420, 17)

def orbit(name, w, k):
    c = w / 2
    css = ".a{animation:s 60s linear infinite}.r{animation:s 60s linear infinite reverse}.b{animation:s 80s linear infinite reverse}.f{animation:s 80s linear infinite}@keyframes s{to{transform:rotate(360deg)}}"
    body = f'<g transform="translate({c} {c}) scale({k})">'
    body += f'<circle r="34" fill="{PURPLE}"/>' + text(0, 7, "&lt;/&gt;", 20, NAVY, MONO, 'text-anchor="middle" font-weight="700"')
    for radius, spin, back, color, names in [(95, "a", "r", TEAL, ["Java", "JavaScript", "React", "Next.js"]),
                                             (188, "b", "f", PURPLE, ["Node.js", "Express", "MongoDB", "Tailwind", "HTML", "CSS"])]:
        body += f'<circle r="{radius}" fill="none" stroke="{color}" opacity=".35"/><g class="{spin}">'
        for i, n in enumerate(names):
            t = 2 * math.pi * i / len(names)
            body += f'<g transform="translate({radius*math.cos(t):.1f} {radius*math.sin(t):.1f})"><g class="{back}"><rect x="-44" y="-17" width="88" height="34" rx="17" fill="{NAVY}" stroke="{color}"/>{text(0, 5, n, 15, extra=chr(116)+"ext-anchor=\"middle\"")}</g></g>'
        body += "</g>"
    save(name, w, w, "Technologies: Java, JavaScript, React, Next.js, Node.js, Express, MongoDB, Tailwind CSS, HTML, CSS", css, body + "</g>")

orbit("orbit.svg", 500, 1)
orbit("orbit-mobile.svg", 420, .84)
