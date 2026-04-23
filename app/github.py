import os

import requests

API = "https://api.github.com"


def fetch_open_issues(repo, limit=200):
    """Yield (number, title, body, url) for open issues, skipping PRs."""
    token = os.environ.get("GITHUB_TOKEN")
    headers = {"Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"

    issues = []
    page = 1
    while len(issues) < limit:
        resp = requests.get(
            f"{API}/repos/{repo}/issues",
            headers=headers,
            params={"state": "open", "per_page": 100, "page": page},
            timeout=30,
        )
        resp.raise_for_status()
        batch = resp.json()
        if not batch:
            break
        for it in batch:
            if "pull_request" in it:
                continue  # the issues endpoint also returns PRs
            issues.append(
                {
                    "number": it["number"],
                    "title": it["title"],
                    "body": it.get("body") or "",
                    "url": it["html_url"],
                }
            )
        page += 1
    return issues[:limit]
