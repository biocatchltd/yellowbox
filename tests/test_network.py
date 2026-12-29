from socket import create_connection

from docker import DockerClient
from docker.models.containers import Container

from yellowbox import connect, temp_network
from yellowbox.containers import create_and_pull_with_defaults, get_aliases, get_ports
from yellowbox.retry import RetrySpec
from yellowbox.subclasses import RunMixin, SingleContainerService
from yellowbox.utils import DOCKER_EXPOSE_HOST, docker_host_name

REDIS_DEFAULT_PORT = 6379


class RedisService(SingleContainerService, RunMixin):
    """A minimal service, so that these tests don't depend on yellowbox-redis"""

    def __init__(self, docker_client: DockerClient, **kwargs):
        super().__init__(
            create_and_pull_with_defaults(docker_client, "redis:latest", publish_all_ports=True, detach=True), **kwargs
        )

    def client_port(self):
        return get_ports(self.container)[REDIS_DEFAULT_PORT]

    def _ping(self):
        with create_connection((DOCKER_EXPOSE_HOST, self.client_port()), timeout=5) as sock:
            sock.sendall(b"PING\r\n")
            if not sock.recv(16).startswith(b"+PONG"):
                raise ConnectionError("redis is not ready")

    def start(self, retry_spec: RetrySpec | None = None):
        super().start()
        (retry_spec or RetrySpec(attempts=15)).retry(self._ping, OSError)
        return self


def test_no_connect(docker_client: DockerClient, create_and_pull):
    with RedisService.run(docker_client) as redis:
        command = f"nc -z {DOCKER_EXPOSE_HOST} {redis.client_port()}"
        container: Container = create_and_pull(docker_client, "bash:latest", command, remove=True)
        container.start()
        return_status = container.wait()
        assert return_status["StatusCode"] != 0


def test_connect_parent(docker_client: DockerClient, create_and_pull):
    with RedisService.run(docker_client) as redis:
        command = f"nc -z {docker_host_name} {redis.client_port()}"
        container: Container = create_and_pull(docker_client, "bash:latest", command)
        container.start()
        return_status = container.wait()
        assert return_status["StatusCode"] == 0


def test_connect_shared_network(docker_client: DockerClient, create_and_pull):
    with temp_network(docker_client) as network, RedisService.run(docker_client) as redis, connect(
        network, redis
    ) as aliases:
        command = f"nc -z {aliases[0]} {REDIS_DEFAULT_PORT}"
        container: Container = create_and_pull(docker_client, "bash:latest", command)
        with connect(network, container):
            container.start()
            return_status = container.wait()
        assert return_status["StatusCode"] == 0


def test_connect_with_run(docker_client: DockerClient, create_and_pull):
    with temp_network(docker_client) as network, RedisService.run(docker_client, network=network) as redis:
        command = f"nc -z {get_aliases(redis.container, network)[0]} {REDIS_DEFAULT_PORT}"
        container: Container = create_and_pull(docker_client, "bash:latest", command)
        with connect(network, container):
            container.start()
            return_status = container.wait()
        assert return_status["StatusCode"] == 0
