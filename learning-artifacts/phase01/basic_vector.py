# vector = [3, 2]

# x = vector[0]
# y = vector[1]

# magnitude = (x ** 2 + y ** 2)**0.5

# print(magnitude)


import math

mat_a = [2, 4]
mat_b = [4, 8]

# magnitude_a = mat_a[0]**0.5 + mat_a[1]**0.5
# magnitude_b = mat_b[0]**0.5 + mat_b[1]**0.5

mag_a = math.sqrt(mat_a[0]) + math.sqrt(mat_a[1])
mag_b = math.sqrt(mat_b[0]) + math.sqrt(mat_b[1])

print(mag_a)
print(mag_b)