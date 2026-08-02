import docker


class Beets:
    def __init__(self):
        self.client = docker.from_env()
        self.container = self.client.containers.get("beets")

    def stats(self):
        result = self.container.exec_run("beet stats")
        return result.output.decode()

    def import_file(self, path: str):
        result = self.container.exec_run(["beet", "import", "-q", "-s", path])

        print("Exit:", result.exit_code)
        print(result.output.decode())
