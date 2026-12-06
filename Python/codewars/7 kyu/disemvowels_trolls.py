def disemvowel(t):
    unauth = list('aeuioAEUIO')
    autht = ''
    for char in t:
        if char not in unauth:
            autht += char
    return autht
