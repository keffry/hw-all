# Вопрос 1. test

from operator import add, sub

def a_plus_abs_b(a, b):
    if b < 0:
        op = sub  # a - b = a + |b| (если b < 0)
    else:
        op = add  # a + b = a + |b| (если b >= 0)
    return op(a, b)


def two_of_three(a, b, c):
    return (a**2 + b**2 + c**2) - min(a, b, c)**2



#вопрос 3
def if_function(condition, true_result, false_result):
    if condition:
        return true_result
    else:
        return false_result


def with_if_statement():
    if c():
        return t()
    else:
        return f()


def with_if_function():
    return if_function(c(), t(), f())

def c():
    return True  # Чтобы if всегда выбирал t() true 

def t():
    print(2)     # Печатает 2 при вызове
    return None   # Возвращает None (не важно что)

def f():
    print(1)     # Печатает 1 при вызове
    return None   # Возвращает None (не важно что)



#вопрос 4


def hailstone(n):
    length = 1
    print(n)
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        print(n)
        length += 1
    return length