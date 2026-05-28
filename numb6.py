prices_input = input("Введите цены предметов через пробел: ")
text_prices = prices_input.split()

original_order = []
for item in text_prices:
    original_order.append(int(item))

ascending_order = original_order[:]
descending_order = original_order[:]
reverse_order = original_order[:]

ascending_order.sort()            

descending_order.sort()             
descending_order.reverse()         

reverse_order.reverse()        

print(f"\nСортировка по возрастанию: {ascending_order}")
print(f"Сортировка по убыванию: {descending_order}")
print(f"от старых к новым: {original_order}")
print(f"от новых к старым: {reverse_order}")

