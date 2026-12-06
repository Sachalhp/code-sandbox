'''
This code is meant for CODE WARS.
It may not work.
'''

def count_bits(n):
    r = 0
    while n != 0:
        r = 10 * r + n%2
        n //= 2
    bits = 0
    for k in str(r):
        bits += int(k)

    return bits
