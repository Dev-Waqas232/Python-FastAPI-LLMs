import time
from contextlib import contextmanager


class Timer:
    start: float
    end: float

    def __enter__(self):
        self.start = time.perf_counter()
        return "Starting execution"

    def __exit__(self, exc_type, exc, tb):
        self.end = time.perf_counter()

        print(f'Total Elapsed Time: {self.end - self.start:.6}')


class FileManager:

    def __init__(self, filename, filemode):
        self.f = filename
        self.mode = filemode

    def __enter__(self):
        print("Opening the file")
        self.f = open(self.f, self.mode)
        return self.f

    def __exit__(self, exc_type, exc, tb):
        self.f.close()
        print("Closing the file")
        return None


@contextmanager
def Timer():
    start = time.perf_counter()

    try:
        yield "Hello World"
    finally:
        end = time.perf_counter()

        print(f'Total Elapsed Time: {end - start:.6}')


@contextmanager
def supress_errors():
    try:
        yield "Hello World"
    except ValueError as e:
        pass


config = {
    "PORT": 3000,
    "env": "dev"
}


@contextmanager
def prod_config():
    existing_config = config["env"]
    config["env"] = "prod"

    try:
        print(config)
        yield config

    finally:
        config["env"] = existing_config
        print(config)


with prod_config() as con:
    print(con)

    raise "Error"
