import random

rows_count = int(input("Введите количество подсписков (строк): "))
elements_count = int(input("Введите количество элементов в подсписке: "))

matrix = []

i = 0
while i < rows_count:
    row = []
    j = 0
    while j < elements_count:
        row.append(random.randint(10, 99))
        j += 1
    matrix.append(row)
    i += 1

print("\nСгенерированный вложенный список:")
for row in matrix:
    print(row)
total_sum = 0         
max_row_sum = -1     
best_row_index = 0   

print("\nРасчеты по строкам:")

r = 0
while r < len(matrix):
    current_row_sum = 0  
    c = 0
    while c < len(matrix[r]):
        current_row_sum += matrix[r][c]
        c += 1
        
    print(f"Сумма элементов подсписка (строки) {r}: {current_row_sum}")
    total_sum += current_row_sum

    if current_row_sum > max_row_sum:
        max_row_sum = current_row_sum
        best_row_index = r
        
    r += 1

print(f"\nОбщие итоги:")
print(f"Общая сумма всех элементов: {total_sum}")
print(f"Строка с максимальной суммой: индекс {best_row_index} (сумма: {max_row_sum})")
