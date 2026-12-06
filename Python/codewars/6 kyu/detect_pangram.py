'''
This code is meant for CODE WARS.
It may not work.
'''

def is_pangram(st):
    l = list('abcdefghijklmnopqrstuvwxyz')
    majl = list('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
    val = [0] * 26
    for char in st:
        if char in l:
            val[l.index(char)] = 1
        if char in majl:
            val[majl.index(char)] = 1
    for v in val:
        if v == 0:
            return False
    return True
