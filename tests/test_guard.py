import pytest

from migracheck.guard import ensure_local_database


@pytest.mark.parametrize("host", ["127.0.0.1", "localhost"])
def test_local_hosts_are_allowed(host):
    ensure_local_database(f"postgresql://user:pw@{host}:5433/db")


@pytest.mark.parametrize(
    "url",
    [
        "postgresql://user:pw@db.example.com/db",
        "postgresql://user:pw@localhost/db?host=db.example.com",
    ],
)
def test_other_targets_are_refused(url):
    with pytest.raises(ValueError):
        ensure_local_database(url)
