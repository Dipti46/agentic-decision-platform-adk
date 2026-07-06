# SQLite operations

import sqlite3

from config import DATABASE_NAME


def get_connection():
    """
    Create and return SQLite connection.
    """

    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row

    return connection


def execute_query(query, parameters=()):
    """
    Execute INSERT / UPDATE / DELETE query.
    """

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(query, parameters)

    connection.commit()

    connection.close()


def fetch_one(query, parameters=()):
    """
    Return a single record.
    """

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(query, parameters)

    row = cursor.fetchone()

    connection.close()

    return row


def fetch_all(query, parameters=()):
    """
    Return multiple records.
    """

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(query, parameters)

    rows = cursor.fetchall()

    connection.close()

    return rows

def update_document(
    document_id,
    status,
    reminder_enabled,
    reminder_date,
    expiry_date
):
    """
    Update document information.
    """

    execute_query(
        """
        UPDATE user_documents

        SET

            status=?,
            reminder_enabled=?,
            reminder_date=?,
            expiry_date=?

        WHERE id=?
        """,
        (
            status,
            reminder_enabled,
            reminder_date,
            expiry_date,
            document_id
        )
    )

def get_all_documents():
    """
    Return all user documents.
    """

    return fetch_all(
        """
        SELECT *

        FROM user_documents

        ORDER BY document_name
        """
    )

def get_document_links(document_name):
    """
    Return all links for a document.
    """

    return fetch_all(
        """
        SELECT *

        FROM document_links

        WHERE document_name=?

        ORDER BY link_type
        """,
        (document_name,)
    )

def get_education_records():
    """
    Return all education records.
    """

    return fetch_all(
        """
        SELECT *

        FROM education_records

        ORDER BY id
        """
    )

def update_education_record(
    record_id,
    institution_name,
    board_or_university,
    stream,
    percentage,
    cgpa,
    passing_year,
    status
):
    """
    Update education record.
    """

    execute_query(
        """
        UPDATE education_records

        SET

            institution_name=?,
            board_or_university=?,
            stream=?,
            percentage=?,
            cgpa=?,
            passing_year=?,
            status=?

        WHERE id=?
        """,
        (
            institution_name,
            board_or_university,
            stream,
            percentage,
            cgpa,
            passing_year,
            status,
            record_id
        )
    )


def get_user_profile():
    """
    Return the user profile.
    """

    return fetch_one(
        """
        SELECT *

        FROM user_profile

        LIMIT 1
        """
    )


def update_user_profile(
    full_name,
    state,
    district,
    block,
    gram_panchayat,
    age,
    gender,
    category,
    annual_income,
    education,
    occupation
):
    """
    Update user profile.
    """

    execute_query(
        """
        UPDATE user_profile

        SET
            full_name=?,
            state=?,
            district=?,
            block=?,
            gram_panchayat=?,
            age=?,
            gender=?,
            category=?,
            annual_income=?,
            education=?,
            occupation=?

        WHERE id=1
        """,
        (
            full_name,
            state,
            district,
            block,
            gram_panchayat,
            age,
            gender,
            category,
            annual_income,
            education,
            occupation
        )
    )