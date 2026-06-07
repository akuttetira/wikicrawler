from dataclasses import dataclass, field

@dataclass
class Config:
    # Crawl behavior
    seeds: list[str] = field(default_factory=lambda: [
        "https://en.wikipedia.org/wiki/Main_Page"
    ])
    delay: float = 5.0
    concurrency: int = 3
    max_pages: int | None = None
    checkpoint_every: int = 100

    # Storage
    db_path: str = "wiki.db"

    # HTTP
    timeout: int = 30
    max_retries: int = 4
    user_agent: str = "WikiLearnCrawler/1.0 learning project"


# single shared instance imported everywhere
config = Config()