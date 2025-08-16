from typing import Iterator, Optional
from ._http import HttpClient
from .models import Post

class RedditClient:
    def __init__(self, user_agent: str = "reddit-mini-sdk/0.1 (+yourname@example.com)"):
        self._http = HttpClient(base_url="https://www.reddit.com", user_agent=user_agent)

    def iter_subreddit_posts(
        self,
        subreddit: str,
        sort: str = "hot",       
        page_size: int = 100,    
        after: Optional[str] = None,
        max_pages: Optional[int] = None,
    ) -> Iterator[Post]:

        pages = 0
        token = after
        params = {"limit": page_size}
        while True:
            if token:
                params["after"] = token

            payload = self._http.request("GET", f"/r/{subreddit}/{sort}.json", params=params)
            print(payload)

            data = payload.get("data", {})
            children = data.get("children", [])
            for item in children:
                yield Post.from_reddit(item)

            token = data.get("after")
            pages += 1

            if max_pages is not None and pages >= max_pages:
                break
            if not token:
                break
