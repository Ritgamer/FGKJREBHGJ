students = {}

def add_student():
    name = input("Enter student name: ")
    marks = []
    for i in range(1, 6):
        m = int(input(f"Enter marks of subject {i}: "))
        marks.append(m)

    total = sum(marks)
    percentage = total / 5

    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    students[name] = {
        "marks": marks,
        "total": total,
        "percentage": percentage,
        "grade": grade
    }

    print("\nStudent record added successfully!\n")

def view_student():
    name = input("Enter name to search: ")
    if name in students:
        print("\n--- Student Report ---")
        print("Name:", name)
        print("Marks:", students[name]["marks"])
        print("Total:", students[name]["total"])
        print("Percentage:", students[name]["percentage"])
        print("Grade:", students[name]["grade"])
        print("----------------------\n")
    else:
        print("Student not found!\n")

def save_to_file():
    with open("report_cards.txt", "w") as file:
        for name, data in students.items():
            file.write(f"{name} - {data}\n")
    print("All records saved to file!\n")

def menu():
    while True:
        print("===== STUDENT REPORT CARD SYSTEM =====")
        print("1. Add Student Record")
        print("2. View Student Report")
        print("3. Save All to File")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_student()
        elif choice == "3":
            save_to_file()
        elif choice == "4":
            print("Thank you for using the system!")
            break
        else:
            print("Invalid choice! Try again.\n")

menu()
