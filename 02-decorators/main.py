import time
import functools


def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()

        print(f"Elapsed time: {end - start:.6f} seconds")
        return result

    return wrapper


def retry(func):
    turns = 3

    def wrapper(*args, **kwargs):
        exception: Exception

        for i in range(turns):
            try:
                result = func(*args, **kwargs)
                return result
            except Exception as e:
                exception = e
        else:
            raise exception

    return wrapper


@retry
@retry
@timer
@timer
def failure():
    raise "Error"


failure()


@retry
def failure():
    raise "Error"


def memoize(func):
    func_calls = {}

    def wrapper(*args, **kwargs):

        dict_key = args, tuple(sorted(kwargs.items()))

        if dict_key in func_calls:
            print(f'Result from cache is : ',
                  func_calls[dict_key]["result"])
            return func_calls[dict_key]["result"]

        result = func(*args, **kwargs)

        func_calls[dict_key] = {
            "args": args,
            "kwargs": kwargs,
            "result": result
        }

        return result

    return wrapper


@memoize
def sum(a, b):
    print("computing")
    return a + b


def retryWithN(times):
    def actual_deco(func):

        def wrapper(*args, **kwargs):
            exception: Exception

            for i in range(times):
                try:
                    result = func(*args, **kwargs)
                    return result
                except Exception as e:
                    exception = e
            else:
                raise exception

        return wrapper

    return actual_deco
