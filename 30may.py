#пр 1
q=3
b=6
x= q>0 and b >q
print(x)
p= q>10 and b >q
print(p)
print(q>0 or b >q)
print(q<0 or b <q)
a = 'hello'
b = 'world'

print(a == b)
print(a > b)
print(a < b)
num1 = int(input("Введите первое число: "))
num2 = int(input("Введите второе число: "))

print(num1 > num2)

match = int(input("Математика: "))
physical= int(input("Физика: "))
info = int(input("Информатика: "))

#Задание
avg = (match + physical + info) / 3

print(f"Средний балл: {avg: }")
print("Сдал ли студент все предметы:", "Да" if match >= 4 and physical >= 4 and info >= 4 else "Нет")
print("Получает ли студент стипендию:", "Да" if avg >= 4.5 else "Нет")

#пр 2
user = input("Введите что-нибудь: ")
if user != "":
        print("ОК")

number = int(input("Введите число: "))
if number > 0:
    print(1)
else:
    print(-1)