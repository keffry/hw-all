### HW_02: Рекурсия

# Вопрос 1.

def g(n):
    """Возвращает значение G(n), вычисленное рекурсивно.
    >>> g(1)
    1
    >>> g(2)
    2
    >>> g(3)
    3
    >>> g(4)
    10
    >>> g(5)
    22
    """
    if n <= 3:
        return n
    return g(n - 1) + 2 * g(n - 2) + 3 * g(n - 3)


def g_iter(n):
    """Возвращает значение G(n), вычисленное итеративно.
    >>> g_iter(1)
    1
    >>> g_iter(2)
    2
    >>> g_iter(3)
    3
    >>> g_iter(4)
    10
    >>> g_iter(5)
    22
    """
    if n <= 3:
        return n
    a, b, c = 1, 2, 3
    for i in range(4, n + 1):
        next_val = c + 2 * b + 3 * a
        a, b, c = b, c, next_val
    return c

# Вопрос 2.

def has_seven(k):
    """Проверка наличия цифры 7 в k
    >>> has_seven(3)
    False
    >>> has_seven(7)
    True
    >>> has_seven(2734)
    True
    >>> has_seven(2634)
    False
    >>> has_seven(734)
    True
    >>> has_seven(7777)
    True
    """
    return k % 10 == 7 or (k >= 10 and has_seven(k // 10))


# Вопрос 3.

"1 2 3 4 5 6 [7] 6 5 4 3 2 1 [0] 1 2 [3] 2 1 0 [-1] 0 1 2 3 4 [5] [4] 5 6"

def pingpong(n):
    """Возвращает n-ый элемент последовательности «пинг-понг».

    >>> pingpong(7)
    7
    >>> pingpong(8)
    6
    >>> pingpong(15)
    1
    >>> pingpong(21)
    -1
    >>> pingpong(22)
    0
    >>> pingpong(30)
    6
    >>> pingpong(68)
    2
    >>> pingpong(69)
    1
    >>> pingpong(70)
    0
    >>> pingpong(71)
    1
    >>> pingpong(72)
    0
    >>> pingpong(100)
    2
    """

    def helper(i, current, direction):
        if i == n:
            return current
        if i % 7 == 0 or '7' in str(i):
            return helper(i + 1, current - direction, -direction)
        else:
            return helper(i + 1, current + direction, direction)

    return helper(1, 1, 1)

# Вопрос 4.

def ten_pairs(n):
    """Возвращает число пар цифр в положительном целом n, в сумме образующих 10.

    >>> ten_pairs(7823952)
    3
    >>> ten_pairs(55055)
    6
    >>> ten_pairs(9641469)
    6
    """
    def count_pairs(d, rest):
        if rest == 0:
            return 0
        return (1 if d + rest % 10 == 10 else 0) + count_pairs(d, rest // 10)

    if n < 10:
        return 0
    return count_pairs(n % 10, n // 10) + ten_pairs(n // 10)

# Вопрос 5.

def count_change(amount):
    """Возвращает количество способов размена amount киберденьгами.

    >>> count_change(7)
    6
    >>> count_change(10)
    14
    >>> count_change(20)
    60
    >>> count_change(100)
    9828
    """
    def max_coin(a):
        coin = 1
        while coin * 2 <= a:
            coin *= 2
        return coin

    def helper(a, current_coin):
        if a == 0:
            return 1
        if current_coin == 0:
            return 0
        if current_coin > a:
            return helper(a, current_coin // 2)
        return helper(a - current_coin, current_coin) + helper(a, current_coin // 2)

    return helper(amount, max_coin(amount))
