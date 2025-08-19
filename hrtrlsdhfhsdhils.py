import random

def generate_grades(num_students):

    grades = [random.randint(2, 5) for _ in range(num_students)]
    return grades

def count_stats(grades):

    stats = {2: 0, 3: 0, 4: 0, 5: 0}
    for grade in grades:
        stats[grade] += 1
    return stats

def find_min_max(grades):

    min_grade = min(grades)
    max_grade = max(grades)
    return min_grade, max_grade

def calculate_average(grades):

    return sum(grades) / len(grades)

def find_extreme_students(grades, min_grade, max_grade):

    min_students = [i for i, grade in enumerate(grades) if grade == min_grade]
    max_students = [i for i, grade in enumerate(grades) if grade == max_grade]
    return min_students, max_students

def print_results(grades, stats, min_grade, max_grade, average, min_students, max_students):

    print("Список оценок:", grades)
    print("Статистика:")
    for grade, count in stats.items():
        print(f"Оценка {grade}: {count} студентов")
    print(f"Минимальная оценка: {min_grade}")
    print(f"Максимальная оценка: {max_grade}")
    print(f"Средняя оценка: {average:.2f}")
    print("Студенты с минимальной оценкой:", min_students)
    print("Студенты с максимальной оценкой:", max_students)

def main():
    num_students = int(input("Введите количество студентов: "))
    grades = generate_grades(num_students)
    stats = count_stats(grades)
    min_grade, max_grade = find_min_max(grades)
    average = calculate_average(grades)
    min_students, max_students = find_extreme_students(grades, min_grade, max_grade)
    print_results(grades, stats, min_grade, max_grade, average, min_students, max_students)

if __name__ == "__main__":
    main()