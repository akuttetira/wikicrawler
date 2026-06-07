from collections import deque

class Frontier:

    def __init__(self):
        self.backlog = deque()
        self.seen = set()

    def push(self, url):
        if url in self.seen:
            return
        self.backlog.append(url)
        self.seen.add(url)

    def pop(self):
        return self.backlog.popleft()
    
    def is_empty(self):
        if not self.backlog:
            return True
        return False