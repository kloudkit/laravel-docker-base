from kloudkit.testshed import HttpProbe

import pytest


@pytest.fixture(scope="session")
def shed_container_defaults():
  return {
    "image": "laravel",
    "exec": {"user": "laravel", "shell": "bash"},
    "probe": HttpProbe("http://localhost:8000"),
  }
