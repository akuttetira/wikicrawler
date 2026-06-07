from collections import deque
from wikicrawler.crawler.parser import Parser
from wikicrawler.utils.url import normalize
from wikicrawler.storage.sqlite import Storage
from wikicrawler.config import config
import argparse

def pathSearch(source_url, target_url, storage):

    queue = deque()
    seen = set()
    source_url = normalize(source_url)
    target_url = normalize(target_url)

    queue.append((source_url, [source_url]))
    seen.add(source_url)

    while queue:
        url, path = queue.popleft()
        if url == target_url:
            return path
                
        links = storage.getLinks(url)

        for (link,) in links:
            if link in seen:
                continue
            queue.append((link, path + [link]))
            seen.add(link)

    return None

def main():
    storage = Storage(config.db_path)

    parser = argparse.ArgumentParser()
    parser.add_argument("source_title", type=str)
    parser.add_argument("target_title", type=str)


    args = parser.parse_args()

    source_title = args.source_title
    target_title = args.target_title

    source_url = storage.searchTitle(source_title)
    target_url = storage.searchTitle(target_title)


    if source_url is None or target_url is None:
        print("No path found")
        return

    path = pathSearch(source_url, target_url, storage)

    if path is None:
        print("No path found")
    else:
        for stop in path:
            print(stop)

if __name__ == "__main__":
    main()


