
import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    roll_no INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    marks REAL NOT NULL
)
""")
conn.commit()

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Marks")
    print("5. Delete Student")
    print("6. Update Student Name")
    print("7. Exit")

    choice = input("Enter your choice (1-7): ")

    if choice == "1":
        try:
            roll = int(input("Enter roll number: "))
            name = input("Enter name: ").strip()
            marks = float(input("Enter marks (0-100): "))

            if roll <= 0 or not name or not 0 <= marks <= 100:
                print("Invalid student details!")
            else:
                cursor.execute(
                    "INSERT INTO students VALUES (?, ?, ?)",
                    (roll, name, marks)
                )
                conn.commit()
                print("Student added successfully!")

        except ValueError:
            print("Enter valid numbers!")

        except sqlite3.IntegrityError:
            print("Roll number already exists!")

   
    elif choice == "2":
        cursor.execute("SELECT * FROM students ORDER BY roll_no")
        students = cursor.fetchall()

        if students:
            print("\n{:<12} {:<20} {:<10}".format(
                "Roll Number", "Name", "Marks"
            ))
            print("-" * 42)

            for student in students:
                print("{:<12} {:<20} {:<10}".format(
                    student[0], student[1], student[2]
                ))
        else:
            print("No students found!")


    
    elif choice == "3":
        try:
            roll = int(input("Enter roll number to search: "))

            cursor.execute(
                "SELECT * FROM students WHERE roll_no = ?",
                (roll,)
            )
            student = cursor.fetchone()

            if student:
                print("\n--- Student Details ---")
                print("Roll Number:", student[0])
                print("Name:", student[1])
                print("Marks:", student[2])
            else:
                print("Student not found!")

        except ValueError:
            print("Enter a valid roll number!")


    elif choice == "4":
        try:
            roll = int(input("Enter roll number: "))

            if roll <= 0:
                print("Roll number must be positive!")
                continue

            cursor.execute(
                "SELECT * FROM students WHERE roll_no = ?",
                (roll,)
            )
            student = cursor.fetchone()

            if not student:
                print("Student not found!")
                continue

            marks = float(input("Enter new marks (0-100): "))

            if not 0 <= marks <= 100:
                print("Marks must be between 0 and 100!")
            else:
                cursor.execute(
                    "UPDATE students SET marks = ? WHERE roll_no = ?",
                    (marks, roll)
                )
                conn.commit()
                print("Marks updated successfully!")

        except ValueError:
            print("Enter valid numbers!")

    elif choice == "5":
        try:
            roll = int(input("Enter roll number to delete: "))

            if roll <= 0:
                print("Roll number must be positive!")
                continue
            
            
            confirm = input(
                "Confirm delete (yes/no): "
            ).strip().lower()

            if confirm == "yes":
                cursor.execute(
                    "DELETE FROM students WHERE roll_no = ?",
                    (roll,)
                )
                conn.commit()

                if cursor.rowcount:
                    print("Student deleted successfully!")
                else:
                    print("Student not found!")
            else:
                print("Delete cancelled!")

        except ValueError:
            print("Enter a valid roll number!")

    elif choice == "6":
        try:
            roll = int(input("Enter roll number: "))

            if roll <= 0:
                print("Roll number must be positive!")
                continue

            cursor.execute(
                "SELECT * FROM students WHERE roll_no = ?",
                (roll,)
            )
            student = cursor.fetchone()

            if not student:
                print("Student not found!")
                continue

            name = input("Enter new name: ").strip()

            if not name:
                print("Name cannot be empty!")
            else:
                cursor.execute(
                    "UPDATE students SET name = ? WHERE roll_no = ?",
                    (name, roll)
                )
                conn.commit()
                print("Student name updated successfully!")

        except ValueError:
            print("Enter a valid roll number!")

    elif choice == "7":
        print("Thank you for using Student Management System!")
        break

    else:
        print("Invalid choice! Select 1 to 7.")

conn.close()
