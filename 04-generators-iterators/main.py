import itertools


def countdown(n):
    for count in range(n):
        yield n-count


def list_slicing(arr, size):
    idx = 0
    while True:

        if idx >= len(arr):
            break

        yield arr[idx:size+idx]

        idx += size


def even_num(nums):
    for num in nums:
        if num % 2 == 0:
            yield num
        else:
            continue


def square_evens(n):
    for num in n:
        yield num ** 2


nums = itertools.islice(square_evens(even_num(itertools.count())), 5)

for n in nums:
    print(n)
