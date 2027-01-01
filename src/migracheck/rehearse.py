import os
import subprocess
import sys
from pathlib import Path

import psycopg

from migracheck.guard import ensure_local_database
from migracheck.snapshot import find_lost_values, take_snapshot

DEMO_DIR = Path("examples/demo")


def run_alembic(command: str, revision: str) -> None:
    subprocess.run(  # noqa: S603
        [sys.executable, "-m", "alembic", command, revision],
        cwd=DEMO_DIR,
        check=True,
    )


def main() -> int:
    url = os.environ["DATABASE_URL"]
    ensure_local_database(url)
    plain_url = url.replace("postgresql+psycopg://", "postgresql://", 1)

    run_alembic("downgrade", "base")  # start empty
    run_alembic("upgrade", "0001")
    with psycopg.connect(plain_url) as conn:
        conn.execute((DEMO_DIR / "seed.sql").read_text())

    before = take_snapshot(plain_url)
    run_alembic("upgrade", "0002")
    run_alembic("downgrade", "0001")
    after = take_snapshot(plain_url)

    lost = find_lost_values(before, after)
    if lost:
        print(f"BLOCK: phone values lost for ids {lost}")
        return 1
    print("PASS: no phone values lost")
    return 0


if __name__ == "__main__":
    sys.exit(main())
