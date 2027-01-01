import psycopg


def find_lost_values(
    before: dict[int, str | None],
    after: dict[int, str | None],
) -> list[int]:
    """Return ids whose value was lost or changed."""
    lost = []
    for row_id, old_value in before.items():
        if old_value is None:
            continue
        if after.get(row_id) != old_value:
            lost.append(row_id)
    return sorted(lost)


def take_snapshot(url: str) -> dict[int, str | None]:
    """Read every user's phone, keyed by id."""
    with psycopg.connect(url) as conn:
        rows = conn.execute("SELECT id, phone FROM users").fetchall()
    return dict(rows)
