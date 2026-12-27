"""Draws the statistics cards from live GitHub data. Runs daily in GitHub Actions."""
import json, os, datetime, pathlib, urllib.request, re
import profile_card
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
    token = os.getenv("GITHUB_TOKEN")
    if not token:
        raise RuntimeError("GITHUB_TOKEN is required to read contribution totals")
    query = "query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{totalContributions}}}}"
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": {"login": USER}}).encode(),
        headers={"User-Agent": USER, "Authorization": "Bearer " + token, "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        result = json.load(response)
    if result.get("errors") or not result.get("data", {}).get("user"):
        raise RuntimeError("GitHub could not return the contribution calendar")
    contributions = f'{result["data"]["user"]["contributionsCollection"]["contributionCalendar"]["totalContributions"]:,}'
    user = get(f"https://api.github.com/users/{USER}")
    user["stars"] = sum(r["stargazers_count"] for r in repos)
    return user["public_repos"], contributions, langs, user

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
    repos, contributions, langs, user = data
    draw(repos, contributions, langs, "stats.svg", 900)
    draw(repos, contributions, langs, "stats-mobile.svg", 420)
    profile_card.render(repos, contributions, langs, user)

if __name__ == "__main__":
    main(fetch())
