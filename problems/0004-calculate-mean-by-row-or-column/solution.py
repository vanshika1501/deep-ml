def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    means = []  # Isme hum final answers save karenge

    # 1. ROW KA MEAN (Har line ka alag average)
    if mode == 'row':
        for row in matrix:
            # sum(row) se puri line ka total mil jayega
            avg = sum(row) / len(row)
            means.append(avg)

    # 2. COLUMN KA MEAN (Upar se neeche ka average)
    elif mode == 'column':
        total_rows = len(matrix)
        total_cols = len(matrix[0])

        for col in range(total_cols):  # Pehle column pakdo (0, 1, 2...)
            col_total = 0
            for row in range(total_rows):  # Ab us column me neeche jao
                col_total += matrix[row][col]
            
            avg = col_total / total_rows
            means.append(avg)

    return means
