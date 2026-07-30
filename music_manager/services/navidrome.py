import docker


class Navidrome:
    def __init__(self):
        self.client = docker.from_env()
        self.container = self.client.containers.get("navidrome")

    def scan(self):
        self.container.exec_run("navidrome scan")
