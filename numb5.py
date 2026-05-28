items_to_take = int(input("Сколько предметов может унести игрок (N): "))
all_values_input = input("Введите ценности всех предметов через пробел: ")

items_list = []
for number in all_values_input.split():
    items_list.append(int(number))

items_list.sort(reverse=True)
total_value = 0
taken_count = 0

for value in items_list:
    if taken_count < items_to_take and value > 0:
        total_value += value
        taken_count += 1
    else:
        break

print(f"\nМаксимально возможная ценность лута: {total_value}")
