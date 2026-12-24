"""Draws the last twelve months on GitHub for the profile page: a bar for every week, the streaks, the repositories and
the languages. GitHub runs it once a day, next to letters.py and letters.json. Usage: GH_TOKEN=... python3 year.py <login> <folder>"""
import collections
import datetime as dt
import json
import os
import sys
import urllib.request
from pathlib import Path

from letters import Sheet, width

THEMES = {
    "light": {"paper": None, "ink": "#2a2622", "soft": "#5c5852", "accent": "#0f7b69", "line": "#e2d9cb", "shades": ["#0f7b69", "#d4a751", "#6fb3a5", "#8a7a55", "#5c5852"]},
    "dark": {"paper": None, "ink": "#f0f3f2", "soft": "#a5b0b5", "accent": "#36cab3", "line": "#30363d", "shades": ["#36cab3", "#d4a751", "#1f8a7a", "#b39a68", "#7d8a90"]},
}
CALENDAR = "contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}"


def ask(query):
    request = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": query}).encode(),
                                     {"Authorization": f"bearer {os.environ['GH_TOKEN']}", "User-Agent": "profile-page"})
    answer = json.load(urllib.request.urlopen(request, timeout=60))
    if answer.get("errors"):
        sys.exit(f"GitHub refused the question: {answer['errors']}")
    return answer["data"]["user"]


def fetch(login):
    who = f'user(login:"{login}")'
    user = ask(f"{{{who}{{followers{{totalCount}} contributionsCollection{{contributionYears {CALENDAR}}}"
               "all:repositories(privacy:PUBLIC,ownerAffiliations:OWNER){totalCount}"
               "own:repositories(privacy:PUBLIC,ownerAffiliations:OWNER,isFork:false,first:100){nodes{stargazerCount primaryLanguage{name}}}}}")
    years = user["contributionsCollection"]["contributionYears"]
    parts = " ".join(f'y{y}:contributionsCollection(from:"{y}-01-01T00:00:00Z",to:"{y}-12-31T23:59:59Z"){{{CALENDAR}}}' for y in years)
    return user, ask(f"{{{who}{{{parts}}}}}")


def facts(user, years):
    every = {d["date"]: d["contributionCount"] for y in years.values() for w in y["contributionCalendar"]["weeks"] for d in w["contributionDays"]}
    last = user["contributionsCollection"]["contributionCalendar"]
    today = max(d["date"] for w in last["weeks"] for d in w["contributionDays"])
    counted = [(d, n) for d, n in sorted(every.items()) if d <= today]
    longest = run = streak = 0
    for _, n in counted:
        run = run + 1 if n else 0
        longest = max(longest, run)
    for i, (_, n) in enumerate(reversed(counted)):
        if n:
            streak += 1
        elif i:
            break
    repos = user["own"]["nodes"]
    named = collections.Counter(r["primaryLanguage"]["name"] for r in repos if r["primaryLanguage"])
    return {"weeks": [(w["contributionDays"][0]["date"], sum(d["contributionCount"] for d in w["contributionDays"])) for w in last["weeks"]],
            "year": last["totalContributions"], "ever": sum(n for _, n in counted), "since": counted[0][0][:4], "streak": streak, "longest": longest,
            "repos": user["all"]["totalCount"], "stars": sum(r["stargazerCount"] for r in repos), "followers": user["followers"]["totalCount"], "languages": named.most_common(5)}


def bars(s, weeks, x, y, wide, high, label):
    top, step, months = max(n for _, n in weeks) or 1, wide / len(weeks), {}
    for i, (day, n) in enumerate(weeks):
        tall = max(2.5, high * n / top)
        s.rect(x + i * step, y + high - tall, step * 0.64, tall, s.t["accent"] if n == top else s.t["ink"])
        months.setdefault(day[:7], x + i * step)
    s.rect(x, y + high + 6, wide, 1.5, s.t["line"])
    last = -999
    for month, at in months.items():
        if at - last > label * 3.4 and at < x + wide - label * 2:
            s.text("mono", dt.date.fromisoformat(month + "-01").strftime("%b"), label, at, y + high + 14 + label, s.t["soft"])
            last = at


def languages(s, named, x, y, wide, high, label, cols):
    total, at = sum(n for _, n in named), x
    for i, (name, n) in enumerate(named):
        w = wide * n / total
        s.rect(at, y, w - (3 if i < len(named) - 1 else 0), high, s.t["shades"][i])
        at += w
        lx, ly = x + (i % cols) * wide / cols, y + high + label * 1.7 + (i // cols) * label * 1.75
        s.add(f'<circle cx="{lx + label * 0.36:.1f}" cy="{ly - label * 0.34:.1f}" r="{label * 0.36:.1f}" fill="{s.t["shades"][i]}"/>')
        s.text("mono", f"{name} {n}", label, lx + label * 1.1, ly, s.t["ink"])


def draw(f, t, phone):
    title = (f"The last twelve months on GitHub: {f['year']:,} contributions. {f['ever']:,} since {f['since']}. Current streak {f['streak']} days, longest {f['longest']} days. "
             f"{f['repos']} public repositories, {f['stars']} stars, {f['followers']} followers. Repositories by language: " + ", ".join(f"{a} {b}" for a, b in f["languages"]) + ".")
    row = [(f"{f['ever']:,}", f"since {f['since']}"), (f"{f['streak']}", "days in a row now"), (f"{f['longest']}", "days, longest streak"), (f"{f['repos']}", "public repositories"), (f"{f['stars']}", "stars"), (f"{f['followers']}", "followers")]
    if phone:
        s = Sheet(640, 850, t, title, (36, 36, 36, 24))
        end = s.text("bold", f"{f['year']:,}", 92, 38, 122, t["ink"], -1.5)
        s.text("body", "contributions in", 27, end + 22, 86, t["soft"])
        s.text("body", "the last 12 months", 27, end + 22, 120, t["soft"])
        bars(s, f["weeks"], 40, 160, 560, 170, 21)
        for i, (number, what) in enumerate(row):
            x, y = 40 + (i % 2) * 290, 452 + (i // 2) * 98
            s.text("bold", number, 50, x, y, t["ink"])
            s.text("body", what, 23, x, y + 30, t["soft"])
        languages(s, f["languages"], 40, 716, 560, 16, 23, 3)
        return s.svg()
    s = Sheet(1200, 424, t, title, (42, 38, 42, 28))
    s.text("bold", f"{f['year']:,}", 84, 42, 120, t["ink"], -1.5)
    s.text("body", "contributions in", 21, 45, 158, t["soft"])
    s.text("body", "the last 12 months", 21, 45, 186, t["soft"])
    bars(s, f["weeks"], 322, 44, 834, 146, 14)
    x = 44
    gap = (1112 - sum(max(width("bold", a, 42), width("body", b, 17)) for a, b in row)) / 5
    for number, what in row:
        s.text("bold", number, 42, x - 1, 288, t["ink"])
        s.text("body", what, 17, x, 314, t["soft"])
        x += max(width("bold", number, 42), width("body", what, 17)) + gap
    languages(s, f["languages"], 44, 348, 1112, 11, 16, 5)
    return s.svg()


if __name__ == "__main__":
    f, folder = facts(*fetch(sys.argv[1])), Path(sys.argv[2])
    folder.mkdir(parents=True, exist_ok=True)
    for name, t in THEMES.items():
        for phone in (False, True):
            (folder / f"year-{'phone-' if phone else ''}{name}.svg").write_text(draw(f, t, phone))
    print({k: v for k, v in f.items() if k != "weeks"})
