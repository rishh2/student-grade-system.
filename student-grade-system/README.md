# Student Grade Management System (Python)

A simple **CSE beginner project** to manage student records, calculate grades, and store them in a CSV file.

---

## Features
- Add student details (Name, Roll Number, Marks in subjects)
- Calculate total, percentage, and grade
- Save and load records from CSV file
- Search student by Roll Number
- Display all students

---

## Requirements
- Python 3.x

No external libraries are required (only `csv` from Python standard library).

---

## How to Run
```bash
cd src
python3 student_grade_system.py
```

---

## Sample Menu
```
1. Add Student
2. View All Students
3. Search Student
4. Save & Exit
```

---

## Repository Structure
```
student-grade-system/
├─ README.md
├─ LICENSE
├─ .gitignore
├─ src/
│  └─ student_grade_system.py
├─ data/
│  └─ students.csv
```

---

## GitHub Upload Guide

### Using GitHub Website
1. Create new repo → `student-grade-system`.
2. Upload all files from this folder.
3. Commit changes.

### Using Git
```bash
cd student-grade-system
git init
git add .
git commit -m "Initial commit: Student Grade Management System"
git branch -M main
git remote add origin https://github.com/<username>/student-grade-system.git
git push -u origin main
```

---

## License
MIT License — Free to use.
