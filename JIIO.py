# Инициализация переменных
var_int = 10
var_float = 8.4
var_str = "No"
user_answer = input("Resolve the equation: 4 * 100 - 54 = ")

correct_answer = 4 * 100 - 54
print("Correct answer:", correct_answer)
print("Your answer:", user_answer)
num1 = float(input("Напишите первое число: "))
num2 = float(input("Напишите второе число: "))
num3 = float(input("Напишите третье число: "))
num4 = float(input("Напишите четвёртое число: "))
sum1 = num1 + num2
sum2 = num3 + num4
result = sum1 / sum2


print("Result:", format(result, ".2f"))
name = input("Ваше имя? ")
age = input("Сколько вам лет? ")
location = input("Где вы живёте? ")
# Увеличение значения var_int в 3.5 раза и присваивание результата var_big
var_big = var_int * 3.5

# Уменьшение значения var_float на единицу
var_float -= 1

# Делениt
var_int / var_float
var_big / var_float

# Изменение значения var_str
var_str = "No" * 2 + "Yes" * 3
print("This is", name)
print("It is", age)
print("(S)he live in", location)
# Вывод значений переменных
print("var_int =", var_int)
print("var_float =", var_float)
print("var_big =", var_big)
print("var_str =", var_str)