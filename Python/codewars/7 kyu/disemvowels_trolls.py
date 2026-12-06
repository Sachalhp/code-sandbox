'''
This code is meant for CODE WARS.
It may not work.
'''

def disemvowel(t):
    unauth = list('aeuioAEUIO')
    autht = ''
    for char in t:
        if char not in unauth:
            autht += char
    return autht
