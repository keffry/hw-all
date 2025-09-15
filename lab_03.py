### Лабораторная работа № 3: Рекурсия

# Вопрос 1
def sum(n):
    """Вычисляет сумму всех положительных целых от 1 до n включительно.
    Считай, что n >= 1.

    >>> sum(1)
    1
    >>> sum(5)  # 1 + 2 + 3 + 4 + 5
    15
    """
    return n * (n + 1) // 2


# Подвопрос 2.1
def sum_every_other_number(n):
    """Возвращает частичную сумму натуральных чисел до n включительно, в которую числа входят через одно.

    >>> sum_every_other_number(8)
    20
    >>> sum_every_other_number(9)
    25
    """
    if n <= 0:
        return 0
    else:
        return n + sum_every_other_number(n - 2)


# Подвопрос 2.2
def fibonacci(n):
    """Возвращает n-ое число Фибоначчи.

    >>> fibonacci(11)
    89
    """
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)


# Подвопрос 2.3
def even_digits(n):
    """Возвращает долю чётных цифр в числе n.

    >>> even_digits(23479837) # 3 / 8
    0.375
    """

    def helper(n, total, evens):
        if n == 0:
            return evens / total if total > 0 else 0.0
        digit = n % 10
        return helper(n // 10, total + 1, evens + (1 if digit % 2 == 0 else 0))

    return helper(abs(n), 0, 0)


# Вопрос 3
def hailstone(n):
    """Выводит последовательность чисел-градин. Возвращает кол-во элементов.

    >>> a = hailstone(10)
    10
    5
    16
    8
    4
    2
    1
    >>> a
    7
    """
    print(n)
    if n == 1:
        return 1
    if n % 2 == 0:
        return 1 + hailstone(n // 2)
    else:
        return 1 + hailstone(3 * n + 1)

    # Вопрос 4
    def gcd(a, b):
        """Возвращает НОД для a и b. Нужно использовать рекурсию.

        >>> gcd(34, 19)
        1
        >>> gcd(39, 91)
        13
        >>> gcd(20, 30)
        10
        >>> gcd(40, 40)
        40
        """
        if b == 0:
            return a
        else:
            return gcd(b, a % b)

    # Вопрос 5
        def paths(m, n):
            """Вычисляет количество путей из одного угла в другой на поле M на N.

            >>> paths(2, 2)
            2
            >>> paths(5, 7)
            210
            >>> paths(117, 1)
            1
            >>> paths(1, 157)
            1
            """
            if m == 1 or n == 1:
                return 1
    return paths(m - 1, n) + paths(m, n - 1)