import threading
import time
from multiprocessing import Process


def count_dummy():
    for i in range(50000000):
        x = i ** 2
        continue


if __name__ == "__main__":
    # t1 = threading.Thread(target=count_dummy)

    # t2 = threading.Thread(target=count_dummy)

    # threads = [t1, t2]

    # start = time.perf_counter()

    # for t in threads:
    #     t.start()

    # for t in threads:
    #     t.join()

    # end = time.perf_counter()

    # print(f'Total Elapsed time: {end - start:.6}')

    p1 = Process(target=count_dummy)
    p2 = Process(target=count_dummy)

    processes = [p1, p2]

    start = time.perf_counter()

    for p in processes:
        p.start()

    for p in processes:
        p.join()

    end = time.perf_counter()

    print(f'Total Elapsed time: {end - start:.6}')
