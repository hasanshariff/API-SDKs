import argparse
from reddit_sdk.client import RedditClient
from reddit_sdk.errors import RedditError, RateLimitError

def main():
    parser = argparse.ArgumentParser(description="Stream Reddit posts with cursor-based pagination.")
    parser.add_argument("--subreddit", required=True, help="e.g., python")
    parser.add_argument("--sort", default="hot", choices=["hot", "new", "top", "rising"])
    parser.add_argument("--page-size", type=int, default=50)
    parser.add_argument("--max-pages", type=int, default=2)
    args = parser.parse_args()

    client = RedditClient(user_agent="reddit-mini-sdk/0.1 (+yourname@example.com)")

    count = 0
    try:
        for post in client.iter_subreddit_posts(
            subreddit=args.subreddit,
            sort=args.sort,
            page_size=args.page_size,
            max_pages=args.max_pages,
        ):
            count += 1
            print(f"[{count:03}] {post.title}  (score={post.score})  {post.permalink}")
    except RateLimitError as e:
        print("Hit rate limit. Try reducing page-size or max-pages. Details:", e)
    except RedditError as e:
        print("Reddit API error:", e)
    except Exception as e:
        print("Unexpected error:", e)

if __name__ == "__main__":
    main()
