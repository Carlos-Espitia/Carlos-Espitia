import os
import sys
import requests
from datetime import datetime

GH_TOKEN = os.environ["GH_TOKEN"]
LAST_RUN_UTC = (sys.argv[1] if len(sys.argv) > 1 else "") or "1970-01-01T00:00:00Z"
USERNAME = "Carlos-Espitia"

# Must match what update_projects.py treats as activity: a repo's pushed_at,
# which moves on every push to any branch (new repos and branches included).
# The user Events API is not used because it silently drops many pushes.
resp = requests.get(
    "https://api.github.com/user/repos",
    headers={"Authorization": f"Bearer {GH_TOKEN}", "Accept": "application/vnd.github+json"},
    params={"sort": "pushed", "direction": "desc", "affiliation": "owner", "per_page": 20},
)
resp.raise_for_status()

last_run = datetime.fromisoformat(LAST_RUN_UTC.replace("Z", "+00:00"))

changed = False
for repo in resp.json():
    if repo["full_name"] == f"{USERNAME}/{USERNAME}":
        continue
    if not repo.get("pushed_at"):
        continue
    pushed = datetime.fromisoformat(repo["pushed_at"].replace("Z", "+00:00"))
    if pushed > last_run:
        changed = True
        break

print("true" if changed else "false")
