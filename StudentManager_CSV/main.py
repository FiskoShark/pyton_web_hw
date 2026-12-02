
import csv

STUDENTS_FILE = "data/studentsData.csv"


def view_all_students():
    """Виводить список усіх студентів."""
    with open(STUDENTS_FILE, "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file, delimiter=";")

        for student in reader:
            print(student)


def main():
    while True:
        print("\n========== МЕНЕДЖЕР СТУДЕНТІВ ==========")
        print("1. Переглянути всіх студентів")
        print("0. Вийти")
        
        choice = input("Ваш вибір: ")

        if choice == "1":
            view_all_students()
        elif choice == "0":
            print("До побачення!")
            break
        else:
            print("Невірний вибір. Спробуйте ще раз.")


if __name__ == "__main__":
    main()
