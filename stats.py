"""Draws assets/stats.svg from the GitHub GraphQL API (public data)."""
import json, os, urllib.request

USER = "Anirudh9247"
Q = """query($u:String!){user(login:$u){
 repositories(ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC,first:100){totalCount nodes{stargazerCount
  languages(first:10,orderBy:{field:SIZE,direction:DESC}){edges{size node{name color}}}}}
 contributionsCollection{contributionCalendar{totalContributions}}}}"""

def fetch():
    req = urllib.request.Request("https://api.github.com/graphql",
        json.dumps({"query": Q, "variables": {"u": USER}}).encode(),
        {"Authorization": "bearer " + os.environ["GITHUB_TOKEN"]})
    return json.load(urllib.request.urlopen(req))["data"]["user"]

THEMES = {"dark": ("#0d1117", "#30363d", "#bc8cff", "#9da7b3", "#c9d1d9"),
          "light": ("#ffffff", "#d0d7de", "#8250df", "#59636e", "#424a53")}

def render(u, theme):
    bg, border, accent, muted, fg = THEMES[theme]
    repos = u["repositories"]
    langs = {}
    for r in repos["nodes"]:
        for e in r["languages"]["edges"]:
            n = e["node"]["name"]
            size, color = langs.get(n, (0, e["node"]["color"] or "#888"))
            langs[n] = (size + e["size"], color)
    top = sorted(langs.items(), key=lambda kv: -kv[1][0])[:5]
    total = sum(v[0] for _, v in top) or 1
    nums = [(u["contributionsCollection"]["contributionCalendar"]["totalContributions"], "contributions (last year)"),
            (repos["totalCount"], "public repositories"),
            (sum(r["stargazerCount"] for r in repos["nodes"]), "stars earned")]
    s = ('<svg xmlns="http://www.w3.org/2000/svg" width="900" height="200" viewBox="0 0 900 200">'
         "<style>text{font-family:'Segoe UI',Ubuntu,Arial,sans-serif}.f{animation:f 1s ease-out both}"
         "@keyframes f{from{opacity:0;transform:translateY(8px)}}</style>"
         '<rect x=".5" y=".5" width="899" height="199" rx="14" fill="'
         f'{bg}" stroke="{border}"/>')
    for i, (v, label) in enumerate(nums):
        x = 150 + i * 300
        s += (f'<g class="f" style="animation-delay:{i*.2}s"><text x="{x}" y="64" text-anchor="middle" font-size="38" font-weight="700" fill="{accent}">{v}</text>'
              f'<text x="{x}" y="90" text-anchor="middle" font-size="14" fill="{muted}">{label}</text></g>')
    x = 40.0
    for i, (name, (size, color)) in enumerate(top):
        wd = 820 * size / total
        s += f'<rect class="f" x="{x:.1f}" y="124" width="{wd:.1f}" height="12" fill="{color}"/>'
        x += wd
        lx = 40 + i * 168
        s += (f'<circle cx="{lx+6}" cy="166" r="6" fill="{color}"/>'
              f'<text x="{lx+18}" y="171" font-size="13" fill="{fg}">{name} {100*size/total:.0f}%</text>')
    return s + "</svg>"

if __name__ == "__main__":
    data = fetch()
    for theme in THEMES:
        open(f"assets/stats-{theme}.svg", "w").write(render(data, theme))
