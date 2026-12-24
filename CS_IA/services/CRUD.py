from .database import get_connection # relative importing is better for modules to remain portable
from datetime import date, datetime # Used for tracking dates in test, also needed for later priority calculations

# CRUD methods for managing Subjects table

def add_subject(subject_name: str): # Adding a new subject as name suggests
    conn = get_connection()
    cursor = conn.cursor()

    try: # Just in case an error occurs
        cursor.execute(
            """
            INSERT INTO Subjects(subject_name)
            VALUES (?)
            """,
            (subject_name,)
            )
        conn.commit()

    finally: # The finally clause ensures the connection is closed regardless of errors
        conn.close()

def get_subjects(): # Returns all subjects as name suggests
    conn = get_connection()
    cursor = conn.cursor()
    subjects = None # In case try clause is triggered - ensures variable is not undefined

    try: # Same as before, just in case of unexpected errors
        cursor.execute(
            "SELECT * FROM Subjects"
        )
        subjects = cursor.fetchall()

    finally: # Closes connection always
        conn.close()

    return subjects # For information, this returns a list where each record is a tuple

def update_subject(subject_id: int, subject_new_name: str): # Updating a subject name, if entered wrong or changes
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            """
            UPDATE Subjects
            SET subject_name = ?
            WHERE subject_id = ?
            """,
            (subject_new_name, subject_id)
        )
        conn.commit()
    finally:
        conn.close()

def delete_subject(subject_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            """
            DELETE FROM Subjects
            WHERE subject_id = ?
            """,
            (subject_id,)
        )
        conn.commit()
    finally:
        conn.close()


# CRUD methods for managing Grades table

def add_grade(subject_id: int, unit:str, score: int | float): # Adding a new grade for a completed test
    if not unit.strip(): # Validates unit is not blank
        raise ValueError("Unit cannot be empty") # ValueError as this catches something that causes a database error
    if not 0 <= score <= 100 or not isinstance(score, (int, float)): # Validates score data range and type
            raise RuntimeError("Score must be between 0 and 100") # RuntimeError used as this is either ValueError OR TypeError respectively
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            """
            INSERT INTO Grades(subject_id, unit, score)
            VALUES (?, ?, ?)
            """,
            (subject_id, unit, score)
        )

        conn.commit()
    finally:
        conn.close()

def get_grades_by_subject(subject_id: int): # Useful to identify weak units
    conn = get_connection()
    cursor = conn.cursor()
    grades = None # Defined so returning does not flag error
    try:
        cursor.execute(
            "SELECT * FROM Grades WHERE subject_id = ?",
            (subject_id,)
        )
        grades = cursor.fetchall()
    finally:
        conn.close()
    return grades

def get_all_grades():
    conn = get_connection()
    cursor = conn.cursor()
    grades = None # Like before, defined so returning does not flag error
    try:
        cursor.execute(
            "SELECT * FROM Grades"
        )
        grades = cursor.fetchall()
    finally:
        conn.close()
    return grades

def update_grade(grade_id: int, subject_id: int, unit: str, score: float): 
    if not unit.strip(): # Validates unit is not blank
        raise ValueError("Unit cannot be empty")
    if not isinstance(score, (int, float)): # Validates data type - must be numeric
        raise TypeError("Score must be numeric") # TypeError as bad data would be flagged by database constraints
    if not 0 <= score <= 100: # Validates score data range
        raise ValueError("Score must be between 0 and 100")
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            """
            UPDATE Grades
            SET subject_id = ?,
            unit = ?,
            score = ?
            WHERE grade_id = ?
            """,
            (subject_id, unit, score, grade_id)
            )
        conn.commit()    
    finally:
        conn.close()

def delete_grade(grade_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            """
            DELETE FROM Grades
            WHERE grade_id = ?
            """,
            (grade_id,)
        )
        conn.commit()
    finally:
        conn.close()

# CRUD methods for managing Tests table

def add_test(subject_id: int, test_date: date, confidence: int, description: str):
    if test_date < date.today(): # Tests is intended for UPCOMING tests, putting them for a previous day wouldn't make sense
        raise ValueError("Date cannot be in the past")
    if not 1 <= confidence <= 5: # Confidence must be between 1 and 5
        raise ValueError("Confidence score must be between 1 and 5")
    description = description.strip() or None # Description field is optional
    
   # Add extra validations HERE

    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            """
            INSERT INTO  Tests(subject_id, date, confidence, description)
            VALUES (?, ?, ?, ?)
            """,
            (subject_id, test_date.isoformat(), confidence, description)
        )
        conn.commit()
    finally:
        conn.close()

def get_tests_by_subject(subject_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    tests = None # Same idea as before
    try:
        cursor.execute(
            "SELECT * FROM Tests WHERE subject_id = ?",
            (subject_id,)
        )
        tests = cursor.fetchall()
    finally:
        conn.close()
    return tests

# Extra utility used for priority calculation
def get_next_test_by_subject(subject_id: int, date: str): # date MUST be passed in via the .isoformat() method
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            """
            SELECT * FROM Tests 
            WHERE subject_id = ?
            AND date >= ?
            ORDER BY date ASC
            LIMIT 1
            """,
            (subject_id, date)
        )
        test = cursor.fetchone()
    finally:
        conn.close()
    return test

def get_all_tests():
    conn = get_connection()
    cursor = conn.cursor()
    tests = None
    try:
        cursor.execute(
            "SELECT * FROM Tests"
        )
        tests = cursor.fetchall()
    finally:
        conn.close()
    return tests

def update_tests(test_id: int, subject_id: int, date: date, confidence: int, description: str): 
    if date < date.today(): # Tests is intended for UPCOMING tests, putting them for a previous day wouldn't make sense
        raise ValueError("Date cannot be in the past")
    if not 1 <= confidence <= 5: # Confidence must be between 1 and 5
        raise ValueError("Confidence score must be between 1 and 5")
    description = description.strip() or None # Description field is optional

    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            """
            UPDATE Tests
            SET subject_id = ?,
            date = ?,
            confidence = ?,
            description = ?
            WHERE test_id = ?
            """,
            (subject_id, date.isoformat(), confidence, description, test_id)
            )
        conn.commit()
    finally:
        conn.close()

def delete_test(test_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            """
            DELETE FROM Tests
            WHERE test_id = ?
            """,
            (test_id,)
        )
        conn.commit()
    finally:
        conn.close()

# CRUD methods for managing Tasks table

def add_task(subject_id: int, name: str, deadline: date, duration: int):
    # Validation here
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO Tasks(subject_id, name, deadline, duration)
        VALUES (?, ?, ?)
        """,
        (subject_id, name, deadline.isoformat(), duration)
    )
    conn.commit()
    conn.close()

def get_all_tasks():
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "SELECT * FROM Tasks"
        )
        tasks = cursor.fetchall()
    finally:
        conn.close()
    return tasks

def get_task_by_id(task_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    task = None
    try:
        cursor.execute(
            """
            SELECT * FROM TASKS
            WHERE task_id = ?
            """,
            (task_id,)
        )
        task = cursor.fetchone()
    finally:
        conn.close()
    return task


def update_tasks(task_id: int, name: str, deadline: date, duration: int):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            """
            UPDATE Tasks
            SET name = ?,
            deadline = ?,
            duration = ?
            WHERE task_id = ?
            """,
            (name, deadline.isoformat(), duration, task_id)
        )
        conn.commit()
    finally:
        conn.close()

def delete_task(task_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            """
            DELETE FROM Tasks
            WHERE task_id = ?
            """,
            (task_id,)
        )
        conn.commit()
    finally:
        conn.close()

# CRUD methods for managing Commitments table

def add_commitment(name: str, start_time: datetime, end_time: datetime):
    if end_time < start_time:
        raise ValueError("End time must be before start time")    
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            """
            INSERT INTO Commitments(name, start_time, end_time)
            VALUES (?, ?, ?)
            """,
            (name, start_time.isoformat(), end_time.isoformat())
        )

        conn.commit()
    finally:
        conn.close()

def get_all_commitments():
    conn = get_connection()
    cursor = conn.cursor()
    commitments = None
    try:
        cursor.execute(
            "SELECT * FROM Commitments"
        )
        commitments = cursor.fetchall()
    finally:
        conn.close()
    return commitments

# def commitments_in_range(range:datetime): FIX THIS LATER
#   conn = get_connection()
#   cursor = conn.cursor()

def update_commitments(commitment_id: int, name: str, start_time: datetime, end_time: datetime):
    if end_time < start_time:
            raise ValueError("End time must be after start time")  
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            """
            UPDATE Commitments
            SET name = ?,
            start_time = ?,
            end_time = ?
            WHERE commitment_id = ?
            """,
            (name, start_time.isoformat(), end_time.isoformat(), commitment_id)
        )
        conn.commit()
    finally:
        conn.close()

def delete_commitments(commitment_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    preference = None
    try:
        cursor.execute(
            """
            DELETE FROM Commitments
            WHERE commitment_id = ?
            """,
            (commitment_id,)
        )
        conn.commit()
        preference = cursor.fetchone()
    finally:
        conn.close()
    return preference

# CRUD methods for managing Preferences table (Only CRU added so far)

def add_preference(subject_id: int, preferred_block_length:int = 30): # Block length measured in minutes
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            """
            INSERT INTO Preferences(subject_id, preferred_block_length)
            VALUES (?, ?)
            """,
            (subject_id, preferred_block_length)
        )
        conn.commit()
    finally:
        conn.close()

def get_preferences_by_subject(subject_id: int): # Pass in subject_id as the field is unique in the database
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            """
            SELECT * FROM Preferences
            WHERE subject_id = ?
            """,
            (subject_id,)
        )
        preference = cursor.fetchone() # Tuple containing pref id, subject id, preferred block len
    finally:
        conn.close()
    return preference

def update_preference(preference_id: int, subject_id: int, preferred_block_length: int):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            """
            UPDATE Preferences
            SET subject_id = ?,
            preferred_block_length = ?
            WHERE preference_id = ?
            """,
            (subject_id, preferred_block_length, preference_id)
        )
        conn.commit()
    finally:
        conn.close()
