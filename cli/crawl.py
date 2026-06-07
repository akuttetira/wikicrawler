import asyncio
import aiohttp
from wikicrawler.crawler.fetcher import Fetcher
from wikicrawler.crawler.parser import Parser
from wikicrawler.crawler.frontier import Frontier
from wikicrawler.config import config
from wikicrawler.storage.sqlite import Storage
from wikicrawler.utils import url

SEED = "https://en.wikipedia.org/wiki/Main_Page"


async def crawl_one(url, fetcher, parser, storage, frontier):
    html = await fetcher.fetch(url)
    if html is None:
        return
    doc = parser.parse(html)


    storage.add(url, doc)

    for link in doc["links"]:
        frontier.push(link)



async def run():
    storage = Storage(config.db_path)
    parser = Parser()
    fetcher = Fetcher(config)
    frontier = Frontier()

    frontier.push(SEED)

    semaphore = asyncio.Semaphore(config.concurrency)

    async with aiohttp.ClientSession() as session:
        fetcher.setSession(session)

        active = set()

        while not frontier.is_empty() or active:
            # Fill available concurrency slots from the frontier
            while not frontier.is_empty() and len(active) < config.concurrency:
                u = frontier.pop()
                task = asyncio.create_task(
                    crawl_one(u, fetcher, parser, storage, frontier)
                )
                active.add(task)

            if active:
                # Yield control to the event loop; wait for at least one task to finish
                done, active = await asyncio.wait(active, return_when=asyncio.FIRST_COMPLETED)
        

def main():
    asyncio.run(run())

if __name__ == "__main__":
    main()