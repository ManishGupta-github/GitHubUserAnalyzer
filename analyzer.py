from collections import Counter

def analyze_repos(repos: list[dict]) -> dict:
    """
    Calculate totals and simple insights from repo list.
    """
    total_repos = len(repos)
    total_stars = 0
    total_forks = 0
    top_lang_counter = Counter()

    most_starred_repo = None
    most_stars = -1

    for r in repos:
        stars = r.get("stargazers_count", 0) or 0
        forks = r.get("forks_count", 0) or 0
        lang = r.get("language")  # can be None

        total_stars += stars
        total_forks += forks
        if lang:
            top_lang_counter[lang] += 1

        if stars > most_stars:
            most_stars = stars
            most_starred_repo = {
                "name": r.get("name"),
                "stars": stars,
                "html_url": r.get("html_url")
            }

    top_language = None
    if top_lang_counter:
        top_language = top_lang_counter.most_common(1)[0][0]

    return {
        "total_repos": total_repos,
        "total_stars": total_stars,
        "total_forks": total_forks,
        "most_starred": most_starred_repo,
        "top_language": top_language,
    }
