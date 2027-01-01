from urllib.parse import urlparse

LOCAL_HOSTS = {"127.0.0.1", "localhost"}


def ensure_local_database(url: str) -> None:
    """Raise ValueError unless the URL points at this machine."""
    parsed = urlparse(url)
    if parsed.hostname not in LOCAL_HOSTS or parsed.query:
        raise ValueError("Refusing to run: the database must be local")
