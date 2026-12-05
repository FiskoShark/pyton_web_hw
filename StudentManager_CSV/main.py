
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
            

def main():
    while True:
        print("\n========== МЕНЕДЖЕР СТУДЕНТІВ ==========")
        print("1. Переглянути всіх студентів")
        print("2. Знайти студента за ім'ям")
        print("0. Вийти")
        
        choice = input("Ваш вибір: ")

        if choice == "1":
            view_all_students()

        elif choice == "2":
            search_student_by_name() 

        elif choice == "0":
            print("До побачення!")
            break

        else:
            print("Невірний вибір. Спробуйте ще раз.")


if __name__ == "__main__":
    main()
