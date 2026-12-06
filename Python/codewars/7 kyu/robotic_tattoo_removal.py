'''
This code is meant for CODE WARS.
It may not work.
'''

def robot(skin_scan: list[list[str]]) -> list[list[str]]:
    M = []
    l1, l2 = len(skin_scan), len(skin_scan[0])
    for i in range(l1):
        M.append([])
        for j in range(l2):
            if skin_scan[i][j] == 'X':
                M[i].append('*')
            else:
                M[i].append(skin_scan[i][j])
    return M
