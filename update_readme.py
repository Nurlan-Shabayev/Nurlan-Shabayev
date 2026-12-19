"""
Fills the "Recently updated" section of README.md with your most
recently pushed public repositories. Run by the GitHub Action daily.
"""
import json
import os
import re
import urllib.request
from datetime import datetime

USER = os.environ.get("GH_USER", "USERNAME")
TOKEN = os.environ.get("GH_TOKEN")
HOW_MANY = 5

url = f"https://api.github.com/users/{USER}/repos?sort=pushed&per_page=30&type=owner"
headers = {"Accept": "application/vnd.github+json"}
if TOKEN:
    headers["Authorization"] = f"Bearer {TOKEN}"
with urllib.request.urlopen(urllib.request.Request(url, headers=headers)) as r:
    repos = json.load(r)

repos = [r for r in repos if not r["fork"] and r["name"] != USER][:HOW_MANY]
if repos:
    lines = []
    for r in repos:
        when = datetime.strptime(r["pushed_at"], "%Y-%m-%dT%H:%M:%SZ").strftime("%b %Y")
        desc = f": {r['description']}" if r["description"] else ""
        lang = f" · {r['language']}" if r["language"] else ""
        lines.append(f"- [{r['name']}]({r['html_url']}){desc} <sub>({when}{lang})</sub>")
    block = "\n".join(lines)
else:
    block = "*This list fills in automatically once there are public repositories.*"

with open("README.md", encoding="utf-8") as f:
    readme = f.read()
new = re.sub(r"(<!-- recent:start -->\n).*?(\n<!-- recent:end -->)",
             lambda m: m.group(1) + block + m.group(2), readme, flags=re.S)
with open("README.md", "w", encoding="utf-8") as f:
    f.write(new)
print("README updated" if new != readme else "No change")
