import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest  # noqa: E402

import store  # noqa: E402
from app import create_app  # noqa: E402


@pytest.fixture
def client():
    store.reset()
    app = create_app()
    app.config["TESTING"] = True
    return app.test_client()