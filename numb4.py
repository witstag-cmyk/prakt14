import random
rows_count = int(input("Введите количество строк: "))
columns_count = int(input("Введите количество элементов в строке: "))

matrix = []
for i in range(rows_count):
    row = []
    for j in range(columns_count):
        row.append(random.randint(1, 10))
    matrix.append(row)

print("\nСгенерированный вложенный список:")
for row in matrix:
    print(row)
search_value = int(input("\nВведите число для поиска (от 1 до 10): "))
found = False

print(f"\nРезультаты поиска для числа {search_value}:")

for r in range(len(matrix)):
    for c in range(len(matrix[r])):
        if matrix[r][c] == search_value:

            print(f"Найдено на позиции: строка {r}, столбец {c}")
            found = True
if not found:
    print("Элемент не найден в списке.")
