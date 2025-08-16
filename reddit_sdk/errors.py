class RedditError(Exception):
    """Base SDK error."""

class AuthenticationError(RedditError):
    pass

class RateLimitError(RedditError):
    pass

class NotFoundError(RedditError):
    pass

class ServerError(RedditError):
    pass

class NetworkError(RedditError):
    pass


def map_error(status_code: int, body_text: str) -> RedditError:
    if status_code == 401:
        return AuthenticationError(body_text)
    if status_code == 404:
        return NotFoundError(body_text)
    if status_code == 429:
        return RateLimitError(body_text)
    if 500 <= status_code < 600:
        return ServerError(body_text)
    return RedditError(f"{status_code}: {body_text[:500]}")
