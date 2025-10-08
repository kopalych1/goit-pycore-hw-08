from functools import cache
import time


@cache
def python_cached_fibonacci(n):
    if n <= 0:
        return 0
    if n == 1:
        return 1

    return python_cached_fibonacci(n - 1) + python_cached_fibonacci(n - 2)


def caching_fibonacci(n):
    cache: dict[int:int] = {1: 1}

    def fib(_n):
        if _n <= 0:
            return 0

        if _n in cache:
            return cache[_n]

        cache[_n] = fib(_n - 1) + fib(_n - 2)
        return cache[_n]

    return fib(n)


if __name__ == "__main__":
    start_time = time.time()
    print(python_cached_fibonacci(950))

    print(
        f"\nTime taken with Python cached fibonacci: {(time.time() - start_time) * 1000} ms\n"
    )

    start_time = time.time()
    print(caching_fibonacci(950))

    print(
        f"\nTime taken with our cached fibonacci: {(time.time() - start_time) * 1000} ms\n"
    )
