from functools import cache, partial
from timeit import repeat, timeit


def factorial_recursive(n):
    if n == 0:
        return 1
    return n * factorial_recursive(n - 1)


def factorial_iterative(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


factorials = {}


def factorial_manual_cache(n):
    if n in factorials:
        return factorials[n]
    if n == 0:
        return 1
    factorials[n] = n * factorial_manual_cache(n - 1)
    return factorials[n]


@cache
def factorial_decorated(n):
    if n == 0:
        return 1
    return n * factorial_decorated(n - 1)


def binomial(n, k, factorial):
    if not isinstance(n, int) or not isinstance(k, int) or not 0 <= k <= n:
        raise ValueError("Нужны целые числа 0 <= k <= n")
    return factorial(n) // (factorial(k) * factorial(n - k))


if __name__ == "__main__":
    methods = [
        ("Рекурсия", factorial_recursive, "pass"),
        ("Цикл", factorial_iterative, "pass"),
        ("Ручной кеш", factorial_manual_cache, factorials.clear),
        ("Декоратор", factorial_decorated, factorial_decorated.cache_clear),
    ]
    repeats = 1000
    print(f"Время {repeats} вычислений C(400, 200), мс")
    print(f"{'Способ':<12} {'C(5, 2)':>7} {'Холодный':>10} {'Тёплый':>10}")
    for name, factorial, setup in methods:
        result = binomial(5, 2, factorial)
        calculate = partial(binomial, 400, 200, factorial)

        cold = sum(repeat(calculate, setup=setup, repeat=repeats, number=1))
        warm = timeit(calculate, number=repeats)
        print(f"{name:<12} {result:>7} {cold * 1000:>10.2f} {warm * 1000:>10.2f}")
