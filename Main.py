import csv, json, os
FILE_CSV = "students.csv"
FILE_JSON = "students.json"
students = []

def load_data():
    global students
    try:
        if os.path.exists(FILE_CSV):
            with open(FILE_CSV, 'r') as file:
                reader = csv.DictReader(file)
                students = list(reader)
    except Exception as e:
        print("Error:", e)

def save_data():
    try:
        with open(FILE_CSV, 'w', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=['name', 'age', 'course'])
            writer.writeheader()
            writer.writerows(students)
        with open(FILE_JSON, 'w') as file:
            json.dump(students, file, indent=4)
        print("Data saved!")
    except Exception as e:
        print("Error:", e)

def add_student():
    try:
        name = input("Enter Student Name: ")
        age = int(input("Enter Age: "))
        course = input("Enter Course: ")
        students.append({'name': name, 'age': age, 'course': course})
        print("Student Added!")
        save_data()
    except ValueError:
        print("Please enter correct age.")

def view_students():
    if len(students) == 0:
        print("No students found.")
    else:
        for i, s in enumerate(students, 1):
            print(f"{i}. Name: {s['name']}, Age: {s['age']}, Course: {s['course']}")

def delete_student():
    view_students()
    try:
        num = int(input("Enter student number to delete: "))
        if 1 <= num <= len(students):
            removed = students.pop(num-1)
            print(f"Deleted: {removed['name']}")
            save_data()
        else:
            print("Invalid number.")
    except ValueError:
        print("Please enter a valid number.")

def main():
    load_data()
    while True:
        print("\n--- Student Record System ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Delete Student")
        print("4. Exit")
        try:
            choice = int(input("Enter your choice (1-4): "))
            if choice == 1:
                add_student()
            elif choice == 2:
                view_students()
            elif choice == 3:
                delete_student()
            elif choice == 4:
                print("Thank you! Program Ended.")
                break
            else:
                print("Please choose 1 to 4 only.")
        except ValueError:
            print("Please enter number only.")

main()
