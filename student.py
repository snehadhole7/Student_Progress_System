# Student Progress System (Python + SQLite)

import sqlite3

# Connect to database
conn = sqlite3.connect('student.db')
cursor = conn.cursor()

# Create table if not exists (with multiple subjects and password)
cursor.execute('''CREATE TABLE IF NOT EXISTS students (
    roll INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    physics INTEGER DEFAULT 0,
    chemistry INTEGER DEFAULT 0,
    maths INTEGER DEFAULT 0,
    ict INTEGER DEFAULT 0,
    english INTEGER DEFAULT 0,
    password TEXT DEFAULT '1234'
)''')
conn.commit()

# Function to add student
def add_student():
    try:
        roll = int(input("Enter Roll Number: "))
        name = input("Enter Name: ")
        physics = int(input("Physics Marks: "))
        chemistry = int(input("Chemistry Marks: "))
        maths = int(input("Maths Marks: "))
        ict = int(input("ICT Marks: "))
        english = int(input("English Marks: "))
        password = input("Password: ")
    except ValueError:
        print("Invalid input. Marks must be integers.")
        return

    try:
        cursor.execute("""
        INSERT INTO students (roll, name, physics, chemistry, maths, ict, english, password)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (roll, name, physics, chemistry, maths, ict, english, password))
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
        print(f"Roll: {row[0]}, Name: {row[1]}, Physics: {row[2]}, Chemistry: {row[3]}, Maths: {row[4]}, ICT: {row[5]}, English: {row[6]}")

# Function to update marks
def update_marks():
    try:
        roll = int(input("Enter Roll Number to update: "))
        physics = int(input("Physics Marks: "))
        chemistry = int(input("Chemistry Marks: "))
        maths = int(input("Maths Marks: "))
        ict = int(input("ICT Marks: "))
        english = int(input("English Marks: "))
    except ValueError:
        print("Invalid input.")
        return

    cursor.execute("SELECT * FROM students WHERE roll = ?", (roll,))
    if cursor.fetchone() is None:
        print("Roll number not found.")
        return

    cursor.execute("""
    UPDATE students
    SET physics=?, chemistry=?, maths=?, ict=?, english=?
    WHERE roll=?
    """, (physics, chemistry, maths, ict, english, roll))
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

# Login function
def check_login(regno, password):
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students WHERE roll=? AND password=?", (regno, password))
    student = cursor.fetchone()
    conn.close()
    if student:
        return True
    else:
        return False

# Function to fetch student marks & calculate result, grade, message
def get_student_result(regno):
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()
    cursor.execute("""
    SELECT name, physics, chemistry, maths, ict, english
    FROM students WHERE roll=?
    """, (regno,))
    student = cursor.fetchone()
    conn.close()

    if student:
        name, physics, chemistry, maths, ict, english = student
        total = physics + chemistry + maths + ict + english
        percentage = total / 5

        # Grade logic
        if percentage >= 85:
            grade = "Excellent"
        elif percentage >= 70:
            grade = "Very Good"
        elif percentage >= 55:
            grade = "Good"
        elif percentage >= 40:
            grade = "Average"
        else:
            grade = "Fail"

        # Pass / Fail logic
        if all(m >= 40 for m in [physics, chemistry, maths, ict, english]):
            result = "PASS"
            message = "🎉 Congratulations!"
        else:
            result = "FAIL"
            message = "You can improve; believe in yourself."

        return {
            "name": name,
            "physics": physics,
            "chemistry": chemistry,
            "maths": maths,
            "ict": ict,
            "english": english,
            "total": total,
            "percentage": percentage,
            "grade": grade,
            "result": result,
            "message": message
        }
    else:
        return None

