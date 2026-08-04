#!/usr/bin/env python3
import json, urllib.request, os

token = os.environ.get("GH_TOKEN", "")
headers = {}
if token:
    headers["Authorization"] = f"Bearer {token}"

def fetch(url):
    req = urllib.request.Request(url, headers=headers)
    return json.loads(urllib.request.urlopen(req).read())

user = fetch("https://api.github.com/users/Christopher-Sch-dev")
repos = fetch("https://api.github.com/users/Christopher-Sch-dev/repos?per_page=100&type=owner")

pub = [r for r in repos if not r.get("fork")]
stars = sum(r.get("stargazers_count", 0) for r in pub)
forks = sum(r.get("forks_count", 0) for r in pub)

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="500" height="220" viewBox="0 0 500 220">
  <rect width="500" height="220" fill="#0d0d0f" rx="10"/>
  <text x="250" y="35" text-anchor="middle" fill="#ff8c00" font-size="20" font-weight="bold" font-family="system-ui">Almas — Stats</text>
  <text x="30" y="75" fill="#a8a8a8" font-size="14" font-family="system-ui">Repositorios públicos</text>
  <text x="470" y="75" text-anchor="end" fill="#ff8c00" font-size="14" font-weight="bold" font-family="system-ui">{user["public_repos"]}</text>
  <text x="30" y="105" fill="#a8a8a8" font-size="14" font-family="system-ui">Estrellas totales</text>
  <text x="470" y="105" text-anchor="end" fill="#ff8c00" font-size="14" font-weight="bold" font-family="system-ui">{stars}</text>
  <text x="30" y="135" fill="#a8a8a8" font-size="14" font-family="system-ui">Forks totales</text>
  <text x="470" y="135" text-anchor="end" fill="#ff8c00" font-size="14" font-weight="bold" font-family="system-ui">{forks}</text>
  <text x="30" y="165" fill="#a8a8a8" font-size="14" font-family="system-ui">Seguidores</text>
  <text x="470" y="165" text-anchor="end" fill="#ff8c00" font-size="14" font-weight="bold" font-family="system-ui">{user["followers"]}</text>
  <text x="30" y="195" fill="#a8a8a8" font-size="14" font-family="system-ui">Siguiendo</text>
  <text x="470" y="195" text-anchor="end" fill="#ff8c00" font-size="14" font-weight="bold" font-family="system-ui">{user["following"]}</text>
</svg>'''

with open("github-stats.svg", "w") as f:
    f.write(svg)
print("SVG generated")
