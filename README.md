# wikicrawler

A Wikipedia scraper that crawls article pages starting from a seed URL, extracts text and links, and stores everything in a local SQLite database. ** Work in progress **

## Requirements

- Python 3.13+
- [conda](https://docs.conda.io/) or any Python virtual environment manager

## Setup

1. **Clone the repository**

   ```bash
   git clone <repo-url>
   cd webScraper
   ```

2. **Create and activate a virtual environment**

   Using conda:

   ```bash
   conda create -n wikicrawler python=3.13
   conda activate wikicrawler
   ```

   Or using venv:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

3. **Install the package and its dependencies**

   ```bash
   pip install -e .
   ```

   This installs `aiohttp`, `beautifulsoup4`, and `lxml`, and registers the `crawl` command.

## Running the crawler

```bash
crawl
```

Or run the module directly:

```bash
python -m wikicrawler.cli.crawl
```

The crawler starts from `https://en.wikipedia.org/wiki/Main_Page` and follows links to other Wikipedia articles. Crawled pages and links are saved to `wiki.db` in the current working directory.

## Configuration

Edit `src/wikicrawler/config.py` to adjust behaviour:

| Setting       | Default     | Description                                   |
| ------------- | ----------- | --------------------------------------------- |
| `concurrency` | `3`         | Number of pages fetched in parallel           |
| `delay`       | `5.0`       | Seconds between requests                      |
| `timeout`     | `30`        | HTTP request timeout in seconds               |
| `db_path`     | `"wiki.db"` | Path to the SQLite database file              |
| `max_pages`   | `None`      | Stop after this many pages (None = unlimited) |

## Viewing the database

Use the `sqlite3` CLI (built into macOS):

```bash
sqlite3 wiki.db
```

Useful queries:

```sql
-- List crawled pages
SELECT url, title FROM pages LIMIT 20;

-- Full-text search across article content
SELECT url, title FROM pages WHERE pages MATCH 'quantum physics';

-- Show links discovered from a page
SELECT target_url FROM links WHERE source_url = 'https://en.wikipedia.org/wiki/Main_Page';

-- Count totals
SELECT COUNT(*) FROM pages;
SELECT COUNT(*) FROM links;
```
