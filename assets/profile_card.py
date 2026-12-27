"""Render the terminal profile card without requiring image libraries."""
from pathlib import Path
from html import escape

OUT = Path(__file__).resolve().parent
BG = "#0b1020"
LINE = "#303956"
PURPLE = "#a88bfa"
TEAL = "#64e5d0"
INK = "#e8e7ff"
MUTED = "#a5b2d0"


def label(x, y, value, size, color, anchor="start", weight="400"):
    return (f'<text x="{x}" y="{y}" fill="{color}" font-family="Consolas,Menlo,monospace" '
            f'font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(value))}</text>')


def render(repos, contributions, langs, user):
    total = sum(langs.values())
    top = sorted(langs.items(), key=lambda item: -item[1])[:3]
    language_text = " · ".join(f"{name} {size / total:.0%}" for name, size in top) if total else "No public language data"
    sections = [
        ("", [("Role", "Software Engineering Student"), ("Kernel", "Node.js (JavaScript runtime)"), ("IDE", "VS Code")]),
        ("", [("Languages.Programming", "JavaScript, Python, Java"), ("Languages.Computer", "HTML, CSS"), ("Languages.Real", "Bangla, English")]),
        ("", [("Stack.Frontend", "React, Next.js, Tailwind CSS"), ("Stack.Backend", "Node.js, Express"), ("Stack.Database", "MongoDB")]),
        ("Contact", [("Email", "rafsana.rr46@gmail.com"), ("LinkedIn", "rafsana-rahman-363275424"),
                     ("GitHub", "rafsanarahman-06"), ("Facebook", "facebook.com/share/1CMgFWk8zo/"),
                     ("Instagram", "rafssana._")]),
        ("GitHub Stats", [("Repos", f"{repos}  ·  Stars: {user.get('stars', 0)}"),
                          ("Community", f"Followers: {user.get('followers', 0)}  ·  Following: {user.get('following', 0)}"),
                          ("Top Languages", language_text), ("Contributions / year", str(contributions))]),
    ]
    for mobile in (False, True):
        w = 440 if mobile else 1000
        x = 20 if mobile else 38
        size = 12 if mobile else 15
        step = 24 if mobile else 23
        y = 36 if mobile else 49
        body = label(x, y, "rafsanarahman-06@github", 16 if mobile else 22, TEAL, weight="700")
        y += step + 4
        for section, rows in sections:
            if section:
                body += label(x, y, section, size, TEAL, weight="700")
                body += f'<path d="M{x + (len(section)+2)*size*.61:.1f} {y-4}H{w-x}" stroke="{LINE}" stroke-dasharray="3 5"/>'
                y += step
            for key, value in rows:
                if mobile:
                    body += label(x, y, key.split(".")[-1] + ":", size, PURPLE)
                    body += label(w-x, y, value, size, INK, "end")
                else:
                    body += label(x, y, key + ":", size, PURPLE)
                    start = x + (len(key)+2)*size*.61 + 10
                    end = w-x - len(value)*size*.61 - 10
                    if end > start:
                        body += f'<path d="M{start:.1f} {y-5}H{end:.1f}" stroke="{LINE}" stroke-dasharray="2 6"/>'
                    body += label(w-x, y, value, size, INK, "end")
                y += step
            y += 5
        body += label(x, y, "$", size, TEAL)
        h = y + (20 if mobile else 28)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
               f'role="img" aria-label="Rafsana Rahman developer profile">'
               f'<rect width="{w}" height="{h}" rx="16" fill="{BG}"/>'
               f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="16" fill="none" stroke="{LINE}"/>{body}</svg>')
        (OUT / ("neofetch-mobile.svg" if mobile else "neofetch.svg")).write_text(svg, encoding="utf-8")


def render_status():
    for mobile in (False, True):
        w = 440 if mobile else 1000
        size = 12 if mobile else 17
        step = 23 if mobile else 28
        x = 20 if mobile else 38
        entries = [
            ("building", ["MentorLagbe & Blood Donation", "Management System (Full-Stack Web)"]),
            ("learning", ["Java, clean code & software design"]),
            ("improving", ["Applying OOP concepts in Java through", "my SkillSwap Club project"]),
            ("practicing", ["Data Structures & Object-Oriented", "Programming"]),
            ("contact", ["rafsana.rr46@gmail.com"]),
        ]
        body = f'<rect width="{w}" height="38" rx="12" fill="#171d33"/>'
        for i, color in enumerate(("#ff7898", "#f2c478", "#6cdeb3")):
            body += f'<circle cx="{x+i*15}" cy="19" r="4.5" fill="{color}"/>'
        body += label(w-x, 24, "rafsanarahman-06@github: ~/now", 10 if mobile else 14, MUTED, "end")
        y = 38 + step + 8
        body += label(x, y, "$ cat status.txt", size, INK)
        y += step * 1.5
        for key, lines in entries:
            if mobile:
                body += label(x, y, key + " →", size, TEAL)
                y += step
                for line in lines:
                    body += label(x+12, y, line, size, INK)
                    y += step
            else:
                body += label(x, y, key.ljust(10) + " → ", size, TEAL)
                body += label(x+145, y, " ".join(lines), size, INK)
                y += step
            y += step * .45
        body += label(x, y+4, "$", size, TEAL)
        h = int(y + 24)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
               f'role="img" aria-label="Right now: building MentorLagbe and Blood Donation Management System; '
               f'learning Java, clean code and software design; improving OOP in SkillSwap Club; '
               f'practicing data structures and object-oriented programming; contact rafsana.rr46@gmail.com">'
               f'<rect width="{w}" height="{h}" rx="14" fill="{BG}"/>'
               f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="none" stroke="{LINE}"/>{body}</svg>')
        (OUT / ("status-mobile.svg" if mobile else "status.svg")).write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    render_status()
