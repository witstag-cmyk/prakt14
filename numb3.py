import random
rows_count = int(input("Введите количество строк: "))
columns_count = int(input("Введите количество элементов в строке: "))

original_matrix = []

for i in range(rows_count):
    row = []
    for j in range(columns_count):
        row.append(random.randint(-50, 50))
    original_matrix.append(row)
filtered_matrix = []

for row in original_matrix:
    filtered_row = [] 
    
    for element in row:
        if element > 0:
            filtered_row.append(element)
            
    filtered_matrix.append(filtered_row)

print("\n Исходный вложенный список")
for row in original_matrix:
    print(row)
print("\n Отфильтрованный вложенный список (только > 0)")
for row in filtered_matrix:
    print(row)
