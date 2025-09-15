""" Домашнее задание № 2 """

# Необходимые определения
from operator import add, mul, sub

square = lambda x: x * x
identity = lambda x: x
triple = lambda x: 3 * x
increment = lambda x: x + 1

# Вопрос 1.

def product(n, term):
    """
    Возвращает произведение первых n членов (terms) последовательности.
    
    Аргументы:
        n (int): количество перемножаемых элементов последовательности.
        term (func): функция одного аргумента.

    >>> product(3, identity)  # 1 * 2 * 3
    6
    >>> product(5, identity)  # 1 * 2 * 3 * 4 * 5
    120
    >>> product(3, square)    # 1^2 * 2^2 * 3^2
    36
    >>> product(5, square)    # 1^2 * 2^2 * 3^2 * 4^2 * 5^2
    14400
    >>> product(3, increment) # (1+1) * (2+1) * (3+1)
    24
    >>> product(3, triple)    # 1*3 * 2*3 * 3*3
    162
    """
    total = 1
    for i in range(1, n + 1):
        total *= term(i)
    return total

def factorial(n):
    """
    Возвращает факториал n при n >= 0, используя функцию product.

    >>> factorial(4)  # 4 * 3 * 2 * 1
    24
    >>> factorial(6)  # 6 * 5 * 4 * 3 * 2 * 1
    720
    """
    return product(n, lambda x: x)

# Вопрос 2.

def accumulate(combiner, base, n, term):
    """
    Возвращает результат объединения первых n членов последовательности.

    >>> accumulate(add, 0, 5, identity)  # 0 + 1 + 2 + 3 + 4 + 5
    15
    >>> accumulate(add, 11, 5, identity)  # 11 + 1 + 2 + 3 + 4 + 5
    26
    >>> accumulate(add, 11, 0, identity)  # 11
    11
    >>> accumulate(add, 11, 3, square)    # 11 + 1^2 + 2^2 + 3^2
    25
    >>> accumulate(mul, 2, 3, square)     # 2 * 1^2 * 2^2 * 3^2
    72
    """
    result = base
    for i in range(1, n + 1):
        result = combiner(result, term(i))
    return result

def summation_using_accumulate(n, term):
    """
    Возвращает сумму term(1) + ... + term(n). Реализация с использованием accumulate.

    >>> summation_using_accumulate(5, square)
    55
    >>> summation_using_accumulate(5, triple)
    45
    """
    return accumulate(add, 0, n, term)

def product_using_accumulate(n, term):
    """
    Возвращает произведение term(1) * ... * term(n). Реализация с использованием accumulate.

    >>> product_using_accumulate(3, lambda x: (x+1)*(x+5)*x)
    48384
    >>> product_using_accumulate(4, square)
    576
    >>> product_using_accumulate(6, triple)
    524880
    """
    return accumulate(mul, 1, n, term)

# Вспомогательные функции для тестов
def identity(x): return x
def square(x): return x * x
def triple(x): return x * 3

#вопрос 3

def double(f):
    """
    Возвращает функцию, применяющую f дважды.

    Аргументы:
        f (func): функция одного аргумента.

    >>> double(square)(2)
    16
    """
    def apply_twice(x):
        return f(f(x))
    return apply_twice

#вопрос 4
def make_repeater(f, n):
    """Возвращает функцию, применяющую f n раз.

    Стандартная реализация:
    """

    def repeated(x):
        result = x
        for _ in range(n):
            result = f(result)
        return result

    return repeated


def make_repeater_oneliner(f, n):
    """Однострочная реализация с использованием compose1 и accumulate"""
    return accumulate(compose1, lambda x: x, n, lambda _: f)


# Вспомогательные функции для тестов
def increment(x): return x + 1


def triple(x): return x * 3


def square(x): return x * x


def compose1(f, g):
    """Возвращает функцию h такую, что h(x) = f(g(x))."""
    return lambda x: f(g(x))


def accumulate(combiner, base, n, term):
    """Общая функция накопления"""
    result = base
    for i in range(1, n + 1):
        result = combiner(result, term(i))
    return result