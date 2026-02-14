from fetcher import fetch_repos
from analyzer import analyze_repos
import os

def main():
    username = input("Enter GitHub username: ").strip()
    token = os.getenv("GITHUB_TOKEN")  # optional: set env var for higher rate limits

    repos = fetch_repos(username, token=token)
    if repos is None:
        print("Error: Invalid username or API issue.")
        return

    result = analyze_repos(repos)

    print("\n--- GitHub User Analysis Report ---")
    print(f"Total Repositories: {result['total_repos']}")
    print(f"Total Stars: {result['total_stars']}")
    print(f"Total Forks: {result['total_forks']}")
    if result['most_starred']:
        print(f"Most Starred Repo: {result['most_starred']['name']}")
        print(f"Stars on Most Starred Repo: {result['most_starred']['stars']}")
        print(f"URL: {result['most_starred']['html_url']}")
    else:
        print("Most Starred Repo: N/A")
    print(f"Top Language Used: {result['top_language'] or 'N/A'}")

if __name__ == "__main__":
    main()
