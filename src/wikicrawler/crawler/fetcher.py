import aiohttp
import asyncio
import random

MAX_RETRIES = 3
RETRYABLE_STATUS = {429, 500, 502, 503, 504}

class Fetcher:
    def __init__(self, config):
        self.config = config
        self.session = None

    def setSession(self, session):
        self.session = session

    async def fetch(self, url: str) -> str | None:
        for attempt in range(MAX_RETRIES):
            try:
                timeout = aiohttp.ClientTimeout(total=self.config.timeout)
                async with self.session.get(
                    url,
                    headers={"User-Agent": self.config.user_agent},
                    timeout=timeout,
                    allow_redirects=True,
                    raise_for_status=True
                ) as resp:
                    return await resp.text()
                
            except aiohttp.ClientResponseError as e:
                if e.status in (404, 403):
                    return None
                if e.status in RETRYABLE_STATUS:
                    wait = self._backoff(attempt, e.status)
                    await asyncio.sleep(wait)
                    continue

            except (aiohttp.ClientConnectorError, asyncio.TimeoutError) as e:
                wait = self._backoff(attempt)
                await asyncio.sleep(wait)

            except Exception as e:
                return None
        return None

    def _backoff(self, attempt, status=None):
        return min(2.0 ** attempt, 60)


