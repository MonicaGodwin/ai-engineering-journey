import math

matrix_a = [2, 4]
matrix_b = [4, 8]

dot_production = (matrix_a[0] * matrix_b[0]) + (matrix_a[1] * matrix_b[1])
magnitude_a = math.sqrt(matrix_a[0]**2 + matrix_a[1]**2)
magnitude_b = math.sqrt(matrix_b[0]**2 + matrix_b[1]**2)
cosine_calculation = magnitude_a * magnitude_b

cosine_similarity = dot_production / cosine_calculation

print(cosine_similarity)