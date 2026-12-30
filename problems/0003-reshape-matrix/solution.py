import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:

    m= new_shape[0]
    n= new_shape[1]

    if len(a)*len(a[0])!= m*n:
        return []

    el=[]
    reshape_matrix =[]

    for i in range(len(a)):
        for j in range(len(a[0])):
            el.append(a[i][j])

    k = 0

    for i in range(m):
        row =[]
        for j in range(n):
            row.append(el[k])
            k+=1
        reshape_matrix.append(row)

    return reshape_matrix
