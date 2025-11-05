# Student Result Management System (Python + SQLite)

import sqlite3

# Connect to database (creates file if not exists)
conn = sqlite3.connect('student.db')
cursor = conn.cursor()

# Create table if not exists
cursor.execute('''CREATE TABLE IF NOT EXISTS students (
    roll INTEGER PRIMARY KEY,
    name TEXT NOT NULL, 
    marks INTEGER NOT NULL
)''')
conn.commit()

# Function to add student
def add_student():
    try:
        roll = int(input("Enter Roll Number: "))
        name = input("Enter Name: ")
        marks = int(input("Enter Marks: "))
    except ValueError:
        print("Invalid input. Roll and marks must be integers.")
        return

    try:
        cursor.execute("INSERT INTO students (roll, name, marks) VALUES (?, ?, ?)", (roll, name, marks))
        conn.commit()
        print("Student Added Successfully.")
    except sqlite3.IntegrityError:
        print("Roll number already exists.")

# Function to view students
def view_students():
    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()

    if len(data) == 0:
        print("No student found.")
        return

    print("\n---- Student Records ----")
    for row in data:
        print(f"Roll: {row[0]}, Name: {row[1]}, Marks: {row[2]}")

# Function to update marks
def update_marks():
    try:
        roll = int(input("Enter Roll Number to update: "))
        new_marks = int(input("Enter New Marks: "))
    except ValueError:
        print("Invalid input.")
        return

    cursor.execute("SELECT * FROM students WHERE roll = ?", (roll,))
    if cursor.fetchone() is None:
        print("Roll number not found.")
        return

    cursor.execute("UPDATE students SET marks = ? WHERE roll = ?", (new_marks, roll))
    conn.commit()
    print("Marks Updated Successfully.")

# Function to delete student
def delete_student():
    try:
        roll = int(input("Enter Roll Number to delete: "))
    except ValueError:
        print("Invalid input.")
        return

    cursor.execute("SELECT * FROM students WHERE roll = ?", (roll,))
    if cursor.fetchone() is None:
        print("Roll number not found.")
        return

    cursor.execute("DELETE FROM students WHERE roll = ?", (roll,))
    conn.commit()
    print("Student Deleted Successfully.")

# Menu
def menu():
    print("\n==== Student Result Management ====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Marks")
    print("4. Delete Student")
    print("5. Exit")

# Run program loop
while True:
    menu()
    try:
        choice = int(input("Enter choice: "))
    except ValueError:
        print("Enter a valid choice.")
        continue

    if choice == 1:
        add_student()
    elif choice == 2:
        view_students()
    elif choice == 3:
        update_marks()
    elif choice == 4:
        delete_student()
    elif choice == 5:
        print("Exiting...")
        break
    else:
        print("Wrong Choice. Try again.")

# Close DB connection
conn.close()
