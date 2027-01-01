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
