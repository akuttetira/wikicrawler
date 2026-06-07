import sqlite3

class Storage:

    def __init__(self, db_path):
        self.connection = sqlite3.connect(db_path)

        self.connection.execute("""
            CREATE VIRTUAL TABLE IF NOT EXISTS pages
            USING fts5(url, title, text, crawled_at)
        """)

        self.connection.execute("""
            CREATE TABLE IF NOT EXISTS links (
                source_url TEXT,
                target_url TEXT,
                PRIMARY KEY(source_url, target_url)
            )
        """)

        self.connection.commit()

    def search(self, query):
        cursor = self.connection.execute("SELECT * FROM pages WHERE pages MATCH ?",
            (query,)
        )
        return cursor.fetchall()
    
    def searchTitle(self, title):
        cursor = self.connection.execute("SELECT url FROM pages WHERE title = ?",
            (title,)
        )
        row = cursor.fetchone()
        return row[0] if row else None
    
    def add(self, url, doc):
        self.connection.execute("INSERT OR IGNORE INTO pages (url, title, text) VALUES (?, ?, ?)", (url, doc["title"], doc["text"]))

        for link in doc["links"]:
            self.connection.execute("INSERT OR IGNORE INTO links VALUES (?, ?)", (url, link))

        self.connection.commit()

    def getLinks(self, url):
        cursor = self.connection.execute("SELECT target_url FROM links WHERE source_url = ?", (url, ))
        return cursor.fetchall()


