import json
import webbrowser
import string

from pathlib import Path


CONFIG_PATH = (
    Path(__file__).parent.parent
    / "config"
    / "commands.json"
)

with open(CONFIG_PATH) as f:
    SITES = json.load(f)

print("Loaded sites:")
print(SITES)


def normalize_site(site: str) -> str:
    return (
        site.lower()
        .strip()
        .strip(string.punctuation)
    )


def open_site(site: str):

    site = normalize_site(site)

    print("[DEBUG] Opening site:", repr(site))

    if site not in SITES:
        return f"Unknown site {site}"

    webbrowser.open(SITES[site])

    return f"Opening {site}"


def search_web(query: str):

    query = (
        query.strip()
        .strip(string.punctuation)
    )

    url = (
        "https://www.google.com/search?q="
        + query.replace(" ", "+")
    )

    webbrowser.open(url)

    return f"Searching {query}"

