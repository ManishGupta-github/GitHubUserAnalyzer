import os
import requests

GITHUB_API = "https://api.github.com"

def fetch_repos(username: str, token: str | None = None):
    """
    Fetch *all* public repositories of a GitHub user (handles pagination).
    Returns list[dict] or None if user not found/error.
    """
    headers = {"Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"

    all_repos = []
    page = 1
    per_page = 100  # max allowed

    while True:
        url = f"{GITHUB_API}/users/{username}/repos"
        params = {"per_page": per_page, "page": page, "type": "all", "sort": "full_name"}
        resp = requests.get(url, headers=headers, params=params, timeout=20)

        # User not found or other error
        if resp.status_code == 404:
            return None
        if resp.status_code != 200:
            # rate limit or other error -> break with what we have (or return None)
            break

        batch = resp.json()
        if not batch:
            break

        all_repos.extend(batch)
        # if less than per_page, last page
        if len(batch) < per_page:
            break
        page += 1

    return all_repos
