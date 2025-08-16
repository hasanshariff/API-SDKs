Reddit Mini SDK

This project was created to learn and understand the fundamentals of APIS and SDKS using the free Reddit API keys as a learning resource.

This project is a minimal Python SDK built for Reddit’s public JSON API. It was designed as a practice exercise to demonstrate how to wrap a real-world API into a simple, developer-friendly interface. The SDK showcases several important integration patterns, including cursor-based pagination using Reddit’s after token, structured error handling with custom exceptions, and retry logic for rate limiting and transient failures.

At its core, the SDK provides a RedditClient class that allows developers to iterate over posts in any subreddit without worrying about pagination tokens or raw JSON. Responses from the API are automatically converted into a typed Post dataclass, making them easier to work with inside Python projects. To complement the SDK, a lightweight CLI tool (cli.py) is included so users can quickly test functionality by fetching posts directly from the command line.

The project is built in Python and depends only on the requests library. After installing the dependency, you can run the CLI with a command such as python cli.py --subreddit python --sort hot --page-size 5 --max-pages 1, which will print out the top posts from the Python subreddit.

Error handling is built in, with specific exceptions for common problems such as hitting Reddit’s rate limits (RateLimitError), requesting a non-existent subreddit (NotFoundError), or encountering server/network issues. This ensures developers integrating with the SDK can write cleaner, more predictable code.

The repository is organized to mirror professional SDK design, with separate modules for HTTP handling, client logic, models, and error mapping. While this project is intentionally lightweight and educational, it demonstrates key principles of SDK development that apply across many APIs. It is licensed under MIT and is not affiliated with Reddit.