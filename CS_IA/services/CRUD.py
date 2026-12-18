from database import get_connection # Just importing the method to connect to db
from datetime import date, datetime # Used for tracking dates in test, also needed for later priority calculations


# VERY IMPORTANT UTILITY (Until GUI adds internal linking)
# As the name suggests, converts subject name to id, it is NOT case sensitive
def subject_name_to_id(subject_name: str):
    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute(
        "SELECT subject_id FROM Subjects WHERE subject_name = ?",
        (subject_name,)
        )
    result = cursor.fetchone()
    conn.close()

    if result is None:
        raise ValueError(f"Subject '{subject_name}' does not exist")

    return result[0]


# CRUD methods for managing Subjects table (Only CR added so far)

def add_subject(subject_name: str):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO Subjects(subject_name)
        VALUES (?)
        """,
        (subject_name,)
    )

    conn.commit()
    conn.close()

def get_all_subjects():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM Subjects"
    )

    subjects = cursor.fetchone

    conn.close()

    return subjects

# CRUD methods for managing Grades table (Only CR added so far)

def add_grade(subject_name: str, unit:str, score: float):
    if not 0 <= score <= 100:
        raise ValueError("Score must be between 0 and 100")
    if not unit.strip():
        raise ValueError("Unit cannot be empty")
    
    subject_id = subject_name_to_id(subject_name)  
    
    conn = get_connection()
    cursor = conn.cursor()  
    cursor.execute(
        """
        INSERT INTO Grades(subject_id, unit, score)
        VALUES (?, ?, ?)
        """,
        (subject_id, unit, score)
    )

    conn.commit()
    conn.close()

def get_grades_by_subject(subject_name: str):
    subject_id = subject_name_to_id(subject_name)
    conn = get_connection
    cursor = conn.cursor()
    
    cursor.execute(
        "SELECT * FROM Grades WHERE subject_id = ?",
        (subject_id)
    )
    grades = cursor.fetchall()
    conn.close()
    return grades

def get_all_grades():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM Grades"
    )
    grades = cursor.fetchall()
    conn.close()
    return grades

# CRUD methods for managing Tests table (Only CR added so far)
def add_test(subject_name: str, date: date, confidence: int, description: str):
    if not 1 <= confidence <= 5:
        raise ValueError("Confidence score must be between 1 and 5")
    description = description.strip() or None
   # Add extra validations HERE

    subject_id = subject_name_to_id(subject_name)

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO  Tests(subject_id, date, confidence, description)
        VALUES (?, ?, ?, ?)
        """,
        (subject_id, date.isoformat(), confidence, description)
    )
    conn.commit()
    conn.close()

def get_tests_by_subject(subject_name: str):
    subject_id = subject_name_to_id(subject_name)
    conn = get_connection
    cursor = conn.cursor()
    
    cursor.execute(
        "SELECT * FROM Tests WHERE subject_id = ?",
        (subject_id)
    )
    tests = cursor.fetchall()
    conn.close()
    return tests

def get_all_tests():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM Tests"
    )
    tests = cursor.fetchall()
    conn.close()
    return tests

# CRUD methods for managing Tasks table (Only CR added so far)

# def add_task(name: str, deadline: date, duration: int):
    # Validation here
    
    subject_id = subject_name_to_id(subject_name)
    
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO  Tasks(subject_id, date, confidence, description)
        VALUES (?, ?, ?, ?)
        """,
        (subject_id, date.isoformat(), confidence, description)
    )
    conn.commit()
    conn.close()