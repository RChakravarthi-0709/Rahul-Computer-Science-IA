from .database import get_connection

def create_subject(subject_name):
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