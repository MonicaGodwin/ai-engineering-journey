matrix_x = [2, 3]
matrix_b = [4, 5]

dot_product = 0
lenght_a = len(matrix_x)
lenght_b = len(matrix_b)
for i in range(lenght_a):
   calculation = matrix_x[i] * matrix_b[i]
   dot_product += calculation
print(dot_product)
print(lenght_a)
print(lenght_b)

