
import csv

STUDENTS_FILE = "data/studentsData.csv"



def view_all_students():
    with open(STUDENTS_FILE, "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file, delimiter=";")

        print("Знайдені заголовки:", reader.fieldnames)

        for student in reader:
            print(student)


def search_student_by_name():
    """Шукає студентів за ім'ям."""

    search_name = input("Введіть ім'я студента: ").strip().lower()

    with open(STUDENTS_FILE, "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file, delimiter=";")

        found = False

        for student in reader:
            if search_name in student["name"].lower():
                print(
                    f"ID: {student['id']} | "
                    f"Ім'я: {student['name']} | "
                    f"Вік: {student['age']} | "
                    f"Оцінка: {student['grade']}"
                )
                found = True

        if not found:
            print("Студента не знайдено.")



def add_student():
    """Додає нового студента до CSV-файлу."""

    ids = []

    with open(STUDENTS_FILE, "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file, delimiter=";")

        for student in reader:
            ids.append(int(student["id"]))

    if ids:
        new_id = max(ids) + 1
    else:
        new_id = 1

    print(f"Новий ID студента: {new_id}")     

    # ------------ ім'я ---------------- #
    while True:
        name = input("Введіть ім'я студента: ").strip()

        if name:
            break

        print("Ім'я не може бути порожнім.")    
    # ------------ вік ---------------- #
    while True:
        try:
            age = int(input("Введіть вік студента: "))

            if age < 16 or age > 100:
                print("Вік повинен бути від 16 до 100 років.")
                continue

            break

        except ValueError:
            print("Помилка! Введіть вік цілим числом.")

    # ------------ оцінки ---------------- #
    grade = input("Введіть оцінку (A, B, C, D, E): ").strip().upper()

    while grade not in ["A", "B", "C", "D", "E"]:
        print("Помилка! Доступні оцінки: A, B, C, D, E.")
        grade = input("Введіть оцінку ще раз: ").strip().upper()

    print(f"Новий студент: ID={new_id}, Ім'я={name}, Вік={age}, Оцінка={grade}")


def main():
    while True:
        print("\n========== МЕНЕДЖЕР СТУДЕНТІВ ==========")
        print("1. Переглянути всіх студентів")
        print("2. Знайти студента за ім'ям")
        print("3. Додати нового студента")
        print("0. Вийти")
        
        choice = input("Ваш вибір: ")

        if choice == "1":
            view_all_students()

        elif choice == "2":
            search_student_by_name()

        elif choice == "3":
            add_student()

        elif choice == "0":
            print("До побачення!")
            break

        else:
            print("Невірний вибір. Спробуйте ще раз.")


if __name__ == "__main__":
    main()
