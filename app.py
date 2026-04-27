arr = [-5.5, 8.1, -3.7, 2.3, -1.2, 4.5, -2.8]
n = len(arr)

print("Исходный массив:", arr)

sum_positive = 0
for i in range(n):
    if arr[i] > 0:
        sum_positive += arr[i]

print(f"1) Сумма положительных элементов: {sum_positive}")

max_abs_index = 0
min_abs_index = 0

for i in range(1, n):
    if abs(arr[i]) > abs(arr[max_abs_index]):
        max_abs_index = i
    if abs(arr[i]) < abs(arr[min_abs_index]):
        min_abs_index = i

print(f"Максимальный по модулю элемент: arr[{max_abs_index}] = {arr[max_abs_index]}, модуль = {abs(arr[max_abs_index])}")
print(f"Минимальный по модулю элемент: arr[{min_abs_index}] = {arr[min_abs_index]}, модуль = {abs(arr[min_abs_index])}")

if abs(max_abs_index - min_abs_index) <= 1:
    print("2) Между элементами нет элементов, произведение = 0")
else:
    product = 1
    start = min(max_abs_index, min_abs_index) + 1
    end = max(max_abs_index, min_abs_index)
    
    print(f"Элементы между ними (индексы с {start} по {end-1}):", end=" ")
    for i in range(start, end):
        product *= arr[i]
        print(arr[i], end=" ")
    
    print(f"\n2) Произведение элементов между ними: {product}")

sorted_arr = arr.copy()

for i in range(n - 1):
    for j in range(n - 1 - i):
        if sorted_arr[j] < sorted_arr[j + 1]:
            temp = sorted_arr[j]
            sorted_arr[j] = sorted_arr[j + 1]
            sorted_arr[j + 1] = temp

print(f"3) Массив, упорядоченный по убыванию: {sorted_arr}")