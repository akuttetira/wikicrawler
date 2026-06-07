from urllib.parse import urlparse, urlsplit, urlunparse

def normalize(url: str) -> str | None:

    parsed = urlparse(url)

    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        return None

    return urlunparse((parsed.scheme.lower(), parsed.netloc.lower(), parsed.path, "", "", ""))

def is_wiki_article(url: str) -> bool:
    parsed = urlparse(url)

    if parsed.netloc != "en.wikipedia.org":
        return False

    if not parsed.path.startswith("/wiki/"):
        return False

    # colon indicates a special page (File:, Category:, Talk:, Help:, etc.)
    suffix = parsed.path[len("/wiki/"):]
    if ":" in suffix:
        return False

    return True
