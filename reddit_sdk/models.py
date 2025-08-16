from dataclasses import dataclass
from typing import Optional

@dataclass
class Post:
    id: str
    title: str
    author: Optional[str]
    score: int
    url: str
    permalink: str

    @staticmethod
    def from_reddit(item: dict) -> "Post":
        d = item.get("data", {})
        return Post(
            id=d.get("id", ""),
            title=d.get("title", ""),
            author=d.get("author"),
            score=int(d.get("score", 0)),
            url=d.get("url", ""),
            permalink="https://www.reddit.com" + d.get("permalink", ""),
        )
