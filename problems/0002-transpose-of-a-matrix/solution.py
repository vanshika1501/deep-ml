def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:
    res =[]
    for i in range(len(a[0])):
        row =[]
        for j in range (len(a)):
            row.append(a[j][i])
        res.append(row)

    return res

    


