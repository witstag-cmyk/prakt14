import random

rows_count = int(input("Введите количество строк матрицы: "))
columns_count = int(input("Введите количество столбцов матрицы: "))

matrix = []

i = 0
while i < rows_count:
    row = []
    j = 0
    while j < columns_count:
        row.append(random.randint(1, 100))
        j += 1
    matrix.append(row)
    i += 1

print("\nСгенерированный вложенный список:")
for row in matrix:
    print(row)

max_element = matrix[0][0]
max_row_index = 0
max_column_index = 0

row_index = 0
while row_index < len(matrix):
    col_index = 0
    while col_index < len(matrix[row_index]):
        
        current_element = matrix[row_index][col_index]
        
        if current_element > max_element:
            max_element = current_element
            max_row_index = row_index
            max_column_index = col_index
            
        col_index += 1
    row_index += 1

print(f"\nРезультирующие данные:")
print(f"Максимальный элемент: {max_element}")
print(f"Индекс строки: {max_row_index}")
print(f"Индекс позиции в строке: {max_column_index}")
