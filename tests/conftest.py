from kloudkit.testshed.docker import Container
from kloudkit.testshed.docker.probes.http_probe import HttpProbe

import pytest


pytest_plugins = ["kloudkit.testshed.fixtures"]


class LaravelContainer(Container):
  DEFAULT_USER = "laravel"
  DEFAULT_SHELL = "bash"


@pytest.fixture(scope="session")
def shed_container_defaults():
  return {
    "image": "laravel",
    "container_class": LaravelContainer,
    "probe": HttpProbe(port=8000),
  }
