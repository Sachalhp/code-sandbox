'''
This code is meant for CODE WARS.
It may not work.
'''

from preloaded import MORSE_CODE


def decode_morse(morse_code):
    start = False
    r = ''
    curchar = ''
    for char in morse_code:
        if char == '.' or char == '-':
            if not start:
                start = True
            if curchar == ' ':
                curchar = ''
            curchar += char
        else:
            if start:
                if curchar == ' ':
                    curchar = '  '
                elif curchar == '  ':
                    r += ' '
                    curchar = ''
                else:
                    r += MORSE_CODE[curchar]
                    curchar = ' '
    r += MORSE_CODE[curchar]
    l = len(r)
    k = True
    while k:
        if r[-1] != ' ':
            k = False
        else:
            r.pop()
    return r
