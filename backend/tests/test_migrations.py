"""Migrations run on a fresh SQLite file: upgrade head, then downgrade base."""
import os
import sqlite3
import subprocess
import sys
from pathlib import Path

BACKEND = Path(__file__).resolve().parent.parent


def _alembic(db: Path, *args: str) -> None:
    env = {**os.environ, "DATABASE_URL": f"sqlite+aiosqlite:///{db}"}
    subprocess.run([sys.executable, "-m", "alembic", *args], cwd=BACKEND, env=env, check=True)


def _tables(db: Path) -> set[str]:
    con = sqlite3.connect(db)
    try:
        rows = con.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
    finally:
        con.close()
    return {r[0] for r in rows} - {"alembic_version"}


def test_upgrade_then_downgrade(tmp_path):
    db = tmp_path / "fresh.db"
    _alembic(db, "upgrade", "head")
    tables = _tables(db)
    assert {"ref_species", "ref_classes", "ref_class_spells", "characters", "character_drafts", "users"} <= tables
    _alembic(db, "downgrade", "base")
    assert _tables(db) == set()


def test_no_create_all_in_migrations():
    for f in (BACKEND / "alembic" / "versions").glob("*.py"):
        assert "create_all" not in f.read_text(), f.name
