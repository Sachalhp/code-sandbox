'''
quadratic equation solver
'''

from math import sqrt


def quadratic(a, b, c):
    if a == 0:
        raise ValueError("a cannot be equal to 0")

    delta = b**2 - 4*a*c
    if delta < 0:
        raise ValueError("imaginary solutions aren't defined yet")

    if delta == 0:
        x = - b/(2*a)
        return x

    x1 = (-b - sqrt(delta)) / (2*a)
    x2 = (-b + sqrt(delta)) / (2*a)
    return x1, x2
