import random
def print_list(lst):
    for i in range(0, len(lst), 10):
        print(lst[i:i+10])
numbers = []
numbers1=[]
# Запрашиваем восемь чисел у пользователя
for i in range(8):
    num = int(input(f"Введите число {i+1}: "))
    numbers.append(num)


print("Сумма чисел:", sum(numbers))
print("Максимальное число:", max(numbers))
print("Минимальное число:", min(numbers))



# Генерируем список из 100 случайных вещественных чисел
numbers1 = [random.random() for i in range(100)]

print("Исходный список:")
print_list(numbers1)

# Сортируем список
numbers1.sort()

print("\nОтсортированный список:")
print_list(numbers1)