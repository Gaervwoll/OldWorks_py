class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.__grades = []

    def add_grade(self, grade):
        if 1 <= grade <= 5:
            self.__grades.append(grade)
        else:
            print("Оценка должна быть от 1 до 5")

    def average_grade(self):
        if not self.__grades:
            return 0.0
        return round(sum(self.__grades) / len(self.__grades), 2)


    def is_excellent(self):
        return self.average_grade() > 4.5

    def get_grades(self):
        return self.__grades

    def set_grades(self, grades):
        if all(1<= grade <= 5 for grade in grades):
            self.__grades = grades
        else:
            print("Оценка должна быть от 1 до 5")

student1 = Student("Артем", 20)
student1.add_grade(5)
student1.add_grade(4)
student1.add_grade(3)

print("Средний балл:", student1.average_grade())
print("Отличник:", student1.is_excellent())