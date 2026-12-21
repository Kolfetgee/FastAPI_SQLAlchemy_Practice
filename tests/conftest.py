from pathlib import Path
import asyncio
import os
import sys

import pytest
from sqlalchemy import text

ROOT_DIR = Path(__file__).resolve().parents[1]

if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

os.environ["TESTING"] = "true"


from src.db.session import async_session, engine
from src.settings.settings import settings


async def reset_db() -> None:
    await engine.dispose()

    async with async_session() as session:
        actual = await session.scalar(text("SELECT current_database()"))
        if not settings.testing or actual != settings.test_db_name or actual == settings.db_name:
            raise RuntimeError("Refusing to reset a non-test database")
        await session.execute(
            text("TRUNCATE TABLE projects, users RESTART IDENTITY")
        )
        await session.commit()

    await engine.dispose()


@pytest.fixture(autouse=True)
def clean_db() -> None:
    asyncio.run(reset_db())
    yield
    asyncio.run(reset_db())
