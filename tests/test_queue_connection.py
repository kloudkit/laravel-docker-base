from kloudkit.testshed import shed_env


def test_queue_connection_skipped_by_default(shed):
  assert "  Skipping queue connection test." in shed.logs()


@shed_env(
  KLOUDKIT_TEST_QUEUE="true",
  QUEUE_CONNECTION="redis",
)
def test_queue_connection_succeeds(docker_sidecar, shed_deferred):
  redis = docker_sidecar("redis:alpine")

  container = shed_deferred(envs={"REDIS_HOST": redis.ip()})
  logs = container.logs()

  assert "==> Testing queue connection..." in logs
  assert "  Queue connection successful." in logs


@shed_env(
  KLOUDKIT_TEST_QUEUE="true",
  QUEUE_CONNECTION="redis",
  REDIS_HOST="nonexistent-host",
  KLOUDKIT_TEST_TIMEOUT=1,
)
def test_queue_connection_fails_without_queue(shed_deferred):
  result = shed_deferred(detach=False, check=False)

  assert not result.ok
  assert "Queue connection failed after 1s." in result.output
