import random

numbers = [random.randint(1, 100) for i in range(10)]
print("Список случайных чисел:", numbers)
numbers = list(range(0, 101, 17))
print("Список с элементами от 0 до 100 и шагом 17:", numbers)
numbers = [random.randint(-100, 100) for i in range(10)]
print("Список чисел:", numbers)

count_negative = sum(1 for num in numbers if num < 0)
print("Количество отрицательных элементов:", count_negative)
words = []
for i in range(5):
    word = input("Введите слово {}: ".format(i+1))
    words.append(word)

lengths = [len(word) for word in words]

print("Список слов:", words)
print("Список длин:", lengths)