import asyncio
import time


async def greetings(name):
    await asyncio.sleep(1)

    print(f'Greetings {name}')


async def bad_apple():
    time.sleep(5)


async def main():
    greeting_1 = greetings("Name 1")

    start = time.perf_counter()

    await greeting_1

    end = time.perf_counter()

    print(f'Elapsed time = {end - start:.6}')

    greeting_2 = greetings("Name 2")

    start = time.perf_counter()

    await greeting_2

    end = time.perf_counter()

    print(f'Elapsed time = {end - start:.6}')

    start = time.perf_counter()

    await asyncio.gather(greetings("waqas"), greetings("waqas 2"), bad_apple())

    end = time.perf_counter()

    print(f'Elapsed time = {end - start:.6}')


result = asyncio.run(main())
print(result)


async def task(l):
    await asyncio.sleep(min(l))

    return list(reversed(l))


async def another_main():
    task_result = asyncio.create_task(task([9, 2, 1]))

    await asyncio.sleep(1.5)

    print("Hello world")

    return await task_result

start = time.perf_counter()
result = asyncio.run(another_main())
end = time.perf_counter()

print(result)

print(f'Total Elapsed time: {end-start:.6}')
