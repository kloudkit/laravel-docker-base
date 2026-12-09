from kloudkit.testshed import HttpProbe, LogProbe, shed_config, shed_env


@shed_config(probe=LogProbe(r"==> Starting queue worker\.\.\.", timeout=15))
@shed_env(KLOUDKIT_MODE="worker", QUEUE_CONNECTION="redis")
def test_worker_mode(docker_sidecar, shed_deferred):
  redis = docker_sidecar("redis:alpine")
  container = shed_deferred(envs={"REDIS_HOST": redis.ip()})
  logs = container.logs()

  assert "Mode:  worker" in logs
  assert "==> Starting queue worker..." in logs
  assert "Queue:      default" in logs
  assert "Connection: default" in logs
  assert "Tries:      3" in logs


@shed_config(probe=LogProbe(r"==> Starting scheduler\.\.\.", timeout=15))
@shed_env(KLOUDKIT_MODE="scheduler")
def test_scheduler_mode(shed):
  logs = shed.logs()

  assert "Mode:  scheduler" in logs
  assert "==> Starting scheduler..." in logs


@shed_config(probe=None)
@shed_env(KLOUDKIT_MODE="migrate")
def test_migrate_mode(shed_deferred):
  output = shed_deferred(detach=False)

  assert "Mode:  migrate" in output
  assert "==> Running migrations..." in output
  assert "==> Setup complete." in output


@shed_env(KLOUDKIT_PORT="9000")
@shed_config(probe=HttpProbe("http://localhost:9000"))
def test_custom_port(shed):
  assert "==> Starting Octane on port 9000..." in shed.logs()
  assert shed.http_status("http://localhost:9000") == 200
