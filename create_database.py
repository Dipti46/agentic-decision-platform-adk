# Creates the SQLite database and all required tables.

import sqlite3
from datetime import datetime

from config import DATABASE_NAME

from government_data import demo_services

# Create database connection
connection = sqlite3.connect(DATABASE_NAME)
cursor = connection.cursor()


def create_tables():
    """
    Create all required database tables.
    """

    # ==========================================================
    # GOVERNMENT KNOWLEDGE BASE
    # ==========================================================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS services (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        resource_type TEXT NOT NULL,

        service_name TEXT NOT NULL,

        service_category TEXT NOT NULL,

        government_level TEXT NOT NULL,

        state TEXT,

        district TEXT,

        block TEXT,

        gram_panchayat TEXT,

        description TEXT,

        required_documents TEXT,

        eligibility TEXT,

        processing_time TEXT,

        fee TEXT,

        official_link TEXT,

        apply_link TEXT,

        source TEXT,

        verified INTEGER DEFAULT 1,

        last_updated TEXT

    )
    """)

    # ==========================================================
    # USER PROFILE
    # ==========================================================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS user_profile (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        full_name TEXT,

        state TEXT,

        district TEXT,

        block TEXT,

        gram_panchayat TEXT,

        age INTEGER,

        gender TEXT,

        category TEXT,

        annual_income REAL,

        education TEXT,

        occupation TEXT

    )
    """)

    # ==========================================================
    # USER DOCUMENTS
    # ==========================================================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS user_documents (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        user_id INTEGER,

        document_name TEXT NOT NULL,

        status TEXT DEFAULT 'Not Available',

        reminder_enabled INTEGER DEFAULT 0,

        reminder_date TEXT,

        expiry_date TEXT,

        last_checked TEXT,

        FOREIGN KEY (user_id)
        REFERENCES user_profile(id)

    )
    """)

    # ==========================================================
    # EDUCATION
    # ==========================================================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS education_records (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        user_id INTEGER,

        education_level TEXT,

        institution_name TEXT,

        board_or_university TEXT,

        stream TEXT,

        percentage REAL,

        cgpa REAL,

        passing_year INTEGER,

        status TEXT,

        FOREIGN KEY (user_id)
        REFERENCES user_profile(id)

    )
    """)

    # ==========================================================
    # DOCUMENT LINKS
    # ==========================================================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS document_links (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        user_id INTEGER,

        document_name TEXT NOT NULL,

        link_type TEXT NOT NULL,

        link_status INTEGER DEFAULT 0,

        FOREIGN KEY (user_id)
        REFERENCES user_profile(id)

    )
    """)

    # ==========================================================
    # USER APPLICATIONS
    # ==========================================================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS user_applications (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        user_id INTEGER,

        resource_name TEXT,

        application_status TEXT,

        applied_on TEXT,

        expected_completion TEXT,

        FOREIGN KEY (user_id)
        REFERENCES user_profile(id)

    )
    """)

    # ==========================================================
    # REMINDERS
    # ==========================================================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS reminders (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        user_id INTEGER,

        title TEXT,

        reminder_date TEXT,

        status TEXT,

        FOREIGN KEY (user_id)
        REFERENCES user_profile(id)

    )
    """)

def insert_demo_data():
    """
    Insert demo government resources.
    """

    cursor.execute("SELECT COUNT(*) FROM services")
    total_records = cursor.fetchone()[0]

    if total_records > 0:
        print("Demo data already exists.")
        #return

    today = datetime.now().strftime("%Y-%m-%d")

    

    cursor.executemany("""
    INSERT INTO services(

        resource_type,
        service_name,
        service_category,
        government_level,
        state,
        district,
        block,
        gram_panchayat,
        description,
        required_documents,
        eligibility,
        processing_time,
        fee,
        official_link,
        apply_link,
        source,
        verified,
        last_updated

    )

    VALUES(
        ?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?
    )

    """, [
    (
        service["resource_type"],
        service["service_name"],
        service["service_category"],
        service["government_level"],
        service["state"],
        service["district"],
        service["block"],
        service["gram_panchayat"],
        service["description"],
        service["required_documents"],
        service["eligibility"],
        service["processing_time"],
        service["fee"],
        service["official_link"],
        service["apply_link"],
        service["source"],
        service["verified"],
        service["last_updated"]
    )

    if isinstance(service, dict)

    else service

    for service in demo_services
]
)

    print("Demo data inserted successfully.")


    # ==========================================================
    # DEMO USER PROFILE
    # ==========================================================

    cursor.execute("SELECT COUNT(*) FROM user_profile")
    total_users = cursor.fetchone()[0]

    if total_users == 0:

        cursor.execute(
            """
            INSERT INTO user_profile(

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

            VALUES(?,?,?,?,?,?,?,?,?,?,?)
            """,
            (
                "",
                "",
                "",
                "",
                "",
                None,
                "",
                "",
                None,
                "",
                ""
            )
        )

        print("Demo user profile inserted successfully.")

    # ==========================================================
    # DEMO USER DOCUMENTS
    # ==========================================================

    cursor.execute("SELECT COUNT(*) FROM user_documents")
    total_documents = cursor.fetchone()[0]

    if total_documents == 0:

        demo_documents = [

            (1, "Aadhaar Card", "Available", 0, None, None, today),

            (1, "PAN Card", "Not Available", 0, None, None, today),

            (1, "Passport", "Not Available", 0, None, None, today),

            (1, "Voter ID", "Available", 0, None, None, today),

            (1, "Driving Licence", "Available", 1, "2027-08-01", "2027-09-01", today),

            (1, "Income Certificate", "Applied", 0, None, None, today),

            (1, "Residence Certificate", "Available", 0, None, None, today),

            (1, "Caste Certificate", "Available", 0, None, None, today),

            (1, "EWS Certificate", "Not Available", 0, None, None, today),

            (1, "Birth Certificate", "Available", 0, None, None, today),

            (1, "Ration Card", "Available", 0, None, None, today),

            (1, "Ayushman Card", "Not Available", 0, None, None, today),

            (1, "Disability Certificate", "Not Available", 0, None, None, today),

            (1, "Student ID", "Available", 0, None, None, today)

        ]

        cursor.executemany(
            """
            INSERT INTO user_documents(

                user_id,
                document_name,
                status,
                reminder_enabled,
                reminder_date,
                expiry_date,
                last_checked

            )

            VALUES(?,?,?,?,?,?,?)
            """,
            demo_documents
        )

        print("Demo user documents inserted successfully.")

        # ==========================================================
        # DEMO EDUCATION RECORDS
        # ==========================================================

        cursor.execute("SELECT COUNT(*) FROM education_records")
        total_education = cursor.fetchone()[0]

        if total_education == 0:

            education_data = [

                (
                    1,
                    "10th",
                    "",
                    "",
                    "",
                    0,
                    None,
                    None,
                    "Not Started"
                ),

                (
                    1,
                    "12th",
                    "",
                    "",
                    "",
                    0,
                    None,
                    None,
                    "Not Started"
                ),

                (
                    1,
                    "Graduation",
                    "",
                    "",
                    "Computer Science & Engineering (Cyber Security)",
                    0,
                    None,
                    None,
                    "Pursuing"
                )

            ]

            cursor.executemany(
                """
                INSERT INTO education_records(

                    user_id,
                    education_level,
                    institution_name,
                    board_or_university,
                    stream,
                    percentage,
                    cgpa,
                    passing_year,
                    status

                )

                VALUES(?,?,?,?,?,?,?,?,?)
                """,
                education_data
            )

            print("Demo education records inserted successfully.")

        # ==========================================================
        # DEMO DOCUMENT LINKS
        # ==========================================================

        cursor.execute("SELECT COUNT(*) FROM document_links")
        total_links = cursor.fetchone()[0]

        if total_links == 0:

            demo_links = [

                # Aadhaar
                (1, "Aadhaar Card", "Mobile Number", 1),
                (1, "Aadhaar Card", "Email", 1),

                # PAN
                (1, "PAN Card", "Aadhaar Card", 0),
                (1, "PAN Card", "Mobile Number", 1),

                # Passport
                (1, "Passport", "Mobile Number", 0),
                (1, "Passport", "Email", 0),

                # Ayushman
                (1, "Ayushman Card", "Aadhaar Card", 1),

                # Student ID
                (1, "Student ID", "College Email", 1)

            ]

            cursor.executemany(
                """
                INSERT INTO document_links(

                    user_id,
                    document_name,
                    link_type,
                    link_status

                )

                VALUES(?,?,?,?)
                """,
                demo_links
            )

            print("Demo document links inserted successfully.")


if __name__ == "__main__":

    create_tables()

    insert_demo_data()

    connection.commit()

    connection.close()

    print("Database initialized successfully.")
