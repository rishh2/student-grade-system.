
import csv
import os

DATA_FILE = os.path.join(os.path.dirname(__file__), "..", "data", "students.csv")

students = []

def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"

def add_student():
    name = input("Enter Student Name: ")
    roll = input("Enter Roll Number: ")
    marks = []
    for i in range(3):
        m = int(input(f"Enter marks for Subject {i+1}: "))
        marks.append(m)
    total = sum(marks)
    percentage = total / 3
    grade = calculate_grade(percentage)
    student = {"name": name, "roll": roll, "marks": marks, "total": total, "percentage": percentage, "grade": grade}
    students.append(student)
    print("Student added successfully!")

def view_students():
    if not students:
        print("No students available.")
        return
    print("\nRoll | Name | Marks | Total | % | Grade")
    for s in students:
        print(f"{s['roll']} | {s['name']} | {s['marks']} | {s['total']} | {s['percentage']:.2f} | {s['grade']}")

def search_student():
    roll = input("Enter Roll Number to search: ")
    for s in students:
        if s["roll"] == roll:
            print(f"Found: {s['name']} | Marks: {s['marks']} | Total: {s['total']} | %: {s['percentage']:.2f} | Grade: {s['grade']}")
            return
    print("Student not found.")

def save_data():
    with open(DATA_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Roll", "Name", "Marks1", "Marks2", "Marks3", "Total", "Percentage", "Grade"])
        for s in students:
            writer.writerow([s["roll"], s["name"], s["marks"][0], s["marks"][1], s["marks"][2], s["total"], f"{s['percentage']:.2f}", s["grade"]])
    print("Data saved to students.csv")

def load_data():
    if not os.path.exists(DATA_FILE):
        return
    with open(DATA_FILE, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            marks = [int(row["Marks1"]), int(row["Marks2"]), int(row["Marks3"])]
            student = {
                "roll": row["Roll"],
                "name": row["Name"],
                "marks": marks,
                "total": int(row["Total"]),
                "percentage": float(row["Percentage"]),
                "grade": row["Grade"]
            }
            students.append(student)

def main():
    load_data()
    while True:
        print("\n--- Student Grade Management System ---")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Save & Exit")
        choice = input("Enter choice: ")
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            save_data()
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()

