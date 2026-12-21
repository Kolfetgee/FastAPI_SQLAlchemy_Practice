"""Run separately without importing the database cleanup fixture."""
import pytest
from sqlalchemy.engine import make_url

from src.settings.settings import Settings


@pytest.mark.parametrize("testing, expected", [(False, "demo"), (True, "demo_test")])
def test_database_target(testing, expected):
    config = Settings(testing=testing, db_name="demo", test_db_name="demo_test",
                      db_password="test@value:/%")
    url = make_url(config.database_url)
    assert url.database == expected
    assert url.password == "test@value:/%"


@pytest.mark.parametrize("target", ["demo", "", "  "])
def test_unsafe_target_rejected(target):
    config = Settings(testing=True, db_name="demo", test_db_name=target)
    with pytest.raises(ValueError, match="TEST_DB_NAME"):
        _ = config.database_url
