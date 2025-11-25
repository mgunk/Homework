class Student():
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def add_courses(self, course_name):
        self.finished_courses.append(course_name)

    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer) and course in lecturer.courses_attached and course in self.courses_in_progress:
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def get_average_grade(self):
        all_grades = []
        for grades_list in self.grades.values():
            all_grades.extend(grades_list)
        return sum(all_grades) / len(all_grades) if all_grades else 0

    def __str__(self):
        all_grades = []
        for grades_list in self.grades.values():
            all_grades.extend(grades_list)

        avg_grade = sum(all_grades) / len(all_grades) if all_grades else 0

        courses_in_progress_str = ', '.join(self.courses_in_progress)
        finished_courses_str = ', '.join(self.finished_courses)

        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {avg_grade}\n"
                f"Курсы в процессе изучения: {courses_in_progress_str}\n"
                f"Завершенные курсы: {finished_courses_str}")

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average_grade() < other.get_average_grade()

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average_grade() == other.get_average_grade()

    def __gt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average_grade() > other.get_average_grade()



class Mentor():
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def __str__(self):
        return f'Имя: {self.name}\nФамилия: {self.surname}'

class Lecturer(Mentor):
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []
        self.grades = {}

    def get_average_grade(self):
        all_grades = []
        for grades_list in self.grades.values():
            all_grades.extend(grades_list)
        return sum(all_grades) / len(all_grades) if all_grades else 0

    def __str__(self):
        all_grades = []
        for grades_list in self.grades.values():
            all_grades.extend(grades_list)

        avg_grade = sum(all_grades) / len(all_grades) if all_grades else 0

        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {avg_grade}")

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.get_average_grade() < other.get_average_grade()

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.get_average_grade() == other.get_average_grade()

    def __gt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.get_average_grade() > other.get_average_grade()



class Reviewer(Mentor):
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"



student_ivan = Student("Иван", "Иванов", "мужской")
student_ivan.courses_in_progress = ["Python", "Git"]
student_ivan.add_courses("Английский язык")

student_maria = Student("Мария", "Петрова", "женский")
student_maria.courses_in_progress = ["Python", "SQL"]
student_maria.add_courses("Математика")

reviewer_alexey = Reviewer("Алексей", "Смирнов")
reviewer_alexey.courses_attached = ["Python"]

reviewer_olga = Reviewer("Ольга", "Кузнецова")
reviewer_olga.courses_attached = ["Git", "SQL"]

lecturer_petr = Lecturer("Петр", "Сидоров")
lecturer_petr.courses_attached = ["Python", "Git"]

lecturer_anna = Lecturer("Анна", "Васильева")
lecturer_anna.courses_attached = ["Python", "SQL"]

reviewer_alexey.rate_hw(student_ivan, "Python", 10)
reviewer_alexey.rate_hw(student_ivan, "Python", 9)
reviewer_alexey.rate_hw(student_maria, "Python", 8)
reviewer_alexey.rate_hw(student_maria, "Python", 10)

reviewer_olga.rate_hw(student_ivan, "Git", 7)
reviewer_olga.rate_hw(student_ivan, "Git", 8)
reviewer_olga.rate_hw(student_maria, "SQL", 9)
reviewer_olga.rate_hw(student_maria, "SQL", 9)

student_ivan.rate_lecture(lecturer_petr, "Python", 10)
student_ivan.rate_lecture(lecturer_petr, "Git", 9)
student_ivan.rate_lecture(lecturer_anna, "Python", 8)

student_maria.rate_lecture(lecturer_petr, "Python", 9)
student_maria.rate_lecture(lecturer_anna, "Python", 10)
student_maria.rate_lecture(lecturer_anna, "SQL", 9)

#проверка метода расчета средней оценки
print(f"Средняя оценка Ивана за ДЗ: {student_ivan.get_average_grade():.2f}")
print(f"Средняя оценка Марии за ДЗ: {student_maria.get_average_grade():.2f}")
print(f"Средняя оценка Петра за лекции: {lecturer_petr.get_average_grade():.2f}")
print(f"Средняя оценка Анны за лекции: {lecturer_anna.get_average_grade():.2f}")

#проверка операторов сравнения
print(f"\nИван имеет большую среднюю оценку, чем Мария? {student_ivan > student_maria}")
print(f"Петр имеет меньшую среднюю оценку, чем Анна? {lecturer_petr < lecturer_anna}")
print(f"Иван равен Марии по средней оценке? {student_ivan == student_maria}")

#проверка метода __str__
print("\n--- Информация о студенте Иване ---")
print(student_ivan)

print("\n--- Информация о студенте Марии ---")
print(student_maria)

print("\n--- Информация о ревьюере Алексее ---")
print(reviewer_alexey)

print("\n--- Информация о ревьюере Ольге ---")
print(reviewer_olga)

print("\n--- Информация о лекторе Петре ---")
print(lecturer_petr)

print("\n--- Информация о лекторе Анне ---")
print(lecturer_anna)

#реализация дополнительных функций
#cредняя оценка за домашние задания по курсу
def calculate_avg_hw_grade(students_list, course_name):
    all_hw_grades = []
    for student in students_list:
        if course_name in student.grades:
            all_hw_grades.extend(student.grades[course_name])
    if not all_hw_grades:
        return f"По курсу {course_name} нет оценок за домашние задания."
    return f"Средняя оценка за домашние задания по курсу {course_name}: {sum(all_hw_grades) / len(all_hw_grades):.2f}"

print("\n--- Результаты расчета средних оценок ---")
print(calculate_avg_hw_grade([student_ivan, student_maria], "Python"))
print(calculate_avg_hw_grade([student_ivan, student_maria], "Git"))
print(calculate_avg_hw_grade([student_ivan, student_maria], "SQL"))

#средняя оценка за лекции по курсу
def calculate_avg_lecture_grade(lecturers_list, course_name):
    all_lecture_grades = []
    for lecturer in lecturers_list:
        if course_name in lecturer.grades:
            all_lecture_grades.extend(lecturer.grades[course_name])
    if not all_lecture_grades:
        return f"По курсу {course_name} нет оценок за лекции."
    return f"Средняя оценка за лекции по курсу {course_name}: {sum(all_lecture_grades) / len(all_lecture_grades):.2f}"

print("\n" + calculate_avg_lecture_grade([lecturer_petr, lecturer_anna], "Python"))
print(calculate_avg_lecture_grade([lecturer_petr, lecturer_anna], "Git"))
print(calculate_avg_lecture_grade([lecturer_petr, lecturer_anna], "SQL"))



