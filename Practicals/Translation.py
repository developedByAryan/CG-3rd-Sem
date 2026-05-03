def matrix_multiply(matrixA, matrixB):
    new_matrix = [[0 for _ in range(3)] for _ in range(3)]

    for i in range(3):
        for j in range(3):
            for k in range(3):
                new_matrix[i][j] = new_matrix[i][j] + matrixA[i][k] * matrixB[k][j]

    return new_matrix


def translation(matrix, translation_factor):
    translation_matrix = [
        [1,0,translation_factor[0]],
        [0,1,translation_factor[1]],
        [0,0,1]
    ]

    translated_matrix = matrix_multiply(matrix, translation_matrix)
    return translated_matrix

pointA = (1,2)
pointB = (3,4)
pointC = (5,3)
matrix = [
    [pointA[0], pointB[0], pointC[0]],
    [pointA[1], pointB[1], pointC[1]],
    [1,1,1]
]

result = translation(matrix , (2,2))
print(result)