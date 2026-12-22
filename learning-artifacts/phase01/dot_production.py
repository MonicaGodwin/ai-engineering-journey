import math

matrix_a = [5, 2]
matrix_b = [8, 8]

dot_product = (matrix_a[0] * matrix_b[0]) + (matrix_a[1] * matrix_b[1])

magnitude_a = math.sqrt(matrix_a[0]** 2 + matrix_a[1]**2)
magnitude_b = math.sqrt(matrix_b[0]** 2 + matrix_b[1]**2)

magnitude_calculation = magnitude_a * magnitude_b

cosine_similarity = dot_product / magnitude_calculation

print(dot_product)
print(magnitude_a)
print(magnitude_b)
print(cosine_similarity)
