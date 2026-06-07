from bs4 import BeautifulSoup
from wikicrawler.utils.url import normalize, is_wiki_article

default_base = "https://en.wikipedia.org"

class Parser:
    def parse(self, html, base=default_base):
        self.base = base
        soup = BeautifulSoup(html, "lxml")

        title = self._extract_title(soup)
        text = self._extract_text(soup)
        links = self._extract_links(soup)

        return {
            "title": title,
            "text": text,
            "links": links
        }

    def _extract_title(self, soup: BeautifulSoup) -> str:
        tag = soup.find(id="firstHeading")
        return tag.get_text(strip=True) if tag else ""

    def _extract_text(self, soup: BeautifulSoup) -> str:
        content = soup.find(id="mw-content-text")
        return content.get_text(separator=" ", strip=True) if content else ""
    
    def _extract_links(self, soup: BeautifulSoup) -> set[str]:
        links = set()
        for a in soup.find_all("a", href=True):
            href = a["href"]

            if href[0] == '/':
                url = self.base + href
            else:
                url = href

            if not is_wiki_article(url):
                continue
            normal_url = normalize(url)
            if normal_url:
                links.add(normal_url)
        return links

