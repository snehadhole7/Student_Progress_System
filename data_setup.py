import sqlite3

# create or connect to database
conn = sqlite3.connect('data.db')
cursor = conn.cursor()

# create table for students
cursor.execute('''
CREATE TABLE IF NOT EXISTS students (
    regno INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    department TEXT,
    attendance INTEGER,
    progress TEXT
)
''')

# insert sample data
cursor.executemany('''
INSERT INTO students (regno, name, department, attendance, progress)
VALUES (?, ?, ?, ?, ?)
''', [
    (101, 'Sneha Anand', 'ENTC', 92, 'Excellent'),
    (102, 'Riya Patil', 'CSE', 85, 'Very Good'),
    (103, 'Amit Sharma', 'IT', 76, 'Good')
])

conn.commit()
conn.close()

print(" Database created successfully with sample student data!")







