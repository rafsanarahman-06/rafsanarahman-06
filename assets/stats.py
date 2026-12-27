"""Draws the statistics cards from live GitHub data. Runs daily in GitHub Actions."""
import json, os, re, datetime, pathlib, urllib.request
USER = "rafsanarahman-06"
OUT = pathlib.Path(__file__).parent

def get(url, api=True):
    headers = {"User-Agent": USER}
    if api and os.getenv("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    body = urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30).read().decode()
    return json.loads(body) if api else body

def fetch():
    repos = [r for r in get(f"https://api.github.com/users/{USER}/repos?per_page=100") if not r["fork"]]
    langs = {}
    for r in repos:
        if r["name"] == USER:
            continue
        for name, size in get(r["languages_url"]).items():
            langs[name] = langs.get(name, 0) + size
    page = get(f"https://github.com/users/{USER}/contributions", api=False)
    contributions = re.search(r"([\d,]+)\s+contributions?\s+in the last year", page).group(1)
    user = get(f"https://api.github.com/users/{USER}")
    return user["public_repos"], contributions, langs

def draw(repos, contributions, langs, name, w):
    total = sum(langs.values())
    top = sorted(langs.items(), key=lambda x: -x[1])[:4]
    font = 'font-family="-apple-system,Segoe UI,Helvetica,Arial,sans-serif"'
    def text(x, y, s, size, fill="#f1f5f9"):
        return f'<text x="{x}" y="{y}" {font} font-size="{size}" fill="{fill}">{s}</text>'
    b = text(28, 40, "GitHub statistics", 20)
    for i, (value, label) in enumerate([(repos, "public repositories"), (contributions, "contributions, last year")]):
        x = 28 + i * (w / 2 - 14)
        b += text(x, 92, value, 38, "#2dd4bf") + text(x, 116, label, 14, "#a5b0cf")
    y = 156
    for lang, size in top:
        pct = 100 * size / total
        b += text(28, y, lang, 14) + text(w - 82, y, f"{pct:.1f}%", 14, "#a5b0cf")
        b += f'<rect x="28" y="{y+8}" width="{w-56}" height="6" rx="3" fill="#1e2750"/><rect x="28" y="{y+8}" width="{(w-56)*pct/100:.1f}" height="6" rx="3" fill="#8b5cf6"/>'
        y += 38
    b += text(28, y + 4, f"Top languages by code size. Updated {datetime.date.today():%d %b %Y}", 12, "#a5b0cf")
    (OUT / name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{y+24}" viewBox="0 0 {w} {y+24}" role="img" aria-label="{repos} public repositories, {contributions} contributions in the last year"><rect width="{w}" height="{y+24}" rx="14" fill="#0b1026"/>{b}</svg>\n', encoding="utf-8")

def main(data):
    draw(*data, "stats.svg", 900)
    draw(*data, "stats-mobile.svg", 420)

if __name__ == "__main__":
    main(fetch())
