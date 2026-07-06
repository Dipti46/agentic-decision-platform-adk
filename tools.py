# All tool functions

from database import fetch_all


def search_services(query: str) -> dict:
    """
    Search services, schemes, certificates and jobs.
    """

    sql = """
    SELECT *
    FROM services
    WHERE
        LOWER(service_name) LIKE LOWER(?)
        OR LOWER(description) LIKE LOWER(?)
        OR LOWER(service_category) LIKE LOWER(?)
    """

    keyword = f"%{query}%"

    rows = fetch_all(
        sql,
        (
            keyword,
            keyword,
            keyword,
        ),
    )

    if not rows:
        return {
            "status": "error",
            "message": "No matching government resource found."
        }

    results = []

    for row in rows:

        results.append({

            "resource_type": row["resource_type"],

            "service_name": row["service_name"],

            "category": row["service_category"],

            "government_level": row["government_level"],

            "state": row["state"],

            "description": row["description"],

            "required_documents": row["required_documents"],

            "eligibility": row["eligibility"],

            "processing_time": row["processing_time"],

            "fee": row["fee"],

            "official_link": row["official_link"],

            "apply_link": row["apply_link"]

        })

    return {

        "status": "success",

        "results": results

    }


def get_user_documents() -> dict:
    """
    Return all saved user documents.
    """

    rows = fetch_all(
        """
        SELECT
            document_name,
            status,
            expiry_date
        FROM user_documents
        """
    )

    documents = []

    for row in rows:

        documents.append({

            "document_name": row["document_name"],

            "status": row["status"],

            "expiry_date": row["expiry_date"]

        })

    return {

        "status": "success",

        "documents": documents

    }


def get_dashboard_summary() -> dict:
    """
    Dashboard summary for the current user.
    """

    rows = fetch_all(
        """
        SELECT
            document_name,
            status,
            expiry_date
        FROM user_documents
        """
    )

    total_documents = len(rows)

    active = 0
    expired = 0

    for row in rows:

        if row["status"] == "Active":
            active += 1
        else:
            expired += 1

    return {

        "status": "success",

        "total_documents": total_documents,

        "active_documents": active,

        "expired_documents": expired

    }

def get_user_profile() -> dict:
    """
    Return current user profile.
    """

    rows = fetch_all(
        """
        SELECT *

        FROM user_profile

        LIMIT 1
        """
    )

    if not rows:
        return {
            "status": "error",
            "message": "User profile not found."
        }

    row = rows[0]

    return {

        "status": "success",

        "profile": {

            "full_name": row["full_name"],

            "state": row["state"],

            "district": row["district"],

            "block": row["block"],

            "gram_panchayat": row["gram_panchayat"],

            "age": row["age"],

            "gender": row["gender"],

            "category": row["category"],

            "annual_income": row["annual_income"],

            "education": row["education"],

            "occupation": row["occupation"]

        }

    }

def get_user_education() -> dict:
    """
    Return all education records.
    """

    rows = fetch_all(
        """
        SELECT *

        FROM education_records

        ORDER BY education_level
        """
    )

    education = []

    for row in rows:

        education.append({

            "education_level": row["education_level"],

            "institution_name": row["institution_name"],

            "board_or_university": row["board_or_university"],

            "stream": row["stream"],

            "percentage": row["percentage"],

            "cgpa": row["cgpa"],

            "passing_year": row["passing_year"],

            "status": row["status"]

        })

    return {

        "status": "success",

        "education": education

    }

def get_document_links() -> dict:
    """
    Return all document links.
    """

    rows = fetch_all(
        """
        SELECT
            document_name,
            link_type,
            link_status

        FROM document_links

        ORDER BY document_name
        """
    )

    links = []

    for row in rows:

        links.append({

            "document_name": row["document_name"],

            "link_type": row["link_type"],

            "link_status": bool(row["link_status"])

        })

    return {

        "status": "success",

        "links": links

    }

def get_user_education() -> dict:
    """
    Return all saved education records.
    """

    rows = fetch_all(
        """
        SELECT
            education_level,
            institution_name,
            board_or_university,
            stream,
            percentage,
            cgpa,
            passing_year,
            status
        FROM education_records
        ORDER BY
            CASE education_level
                WHEN '10th' THEN 1
                WHEN '12th' THEN 2
                WHEN 'Graduation' THEN 3
                ELSE 4
            END
        """
    )

    education = []

    for row in rows:

        education.append({

            "education_level": row["education_level"],

            "institution_name": row["institution_name"],

            "board_or_university": row["board_or_university"],

            "stream": row["stream"],

            "percentage": row["percentage"],

            "cgpa": row["cgpa"],

            "passing_year": row["passing_year"],

            "status": row["status"]

        })

    return {

        "status": "success",

        "education": education

    }

def calculate_eligibility_score() -> dict:
    """
    Calculate a simple eligibility score based on
    available documents and education profile.
    """

    documents_data = get_user_documents()
    education_data = get_user_education()

    score = 0

    strengths = []
    missing = []

    # -----------------------------
    # Document Scoring
    # -----------------------------

    document_scores = {

        "Aadhaar Card": 20,
        "Residence Certificate": 15,
        "Income Certificate": 15,
        "Caste Certificate": 15,
        "Student ID": 10,
        "PAN Card": 10,
        "Passport": 10,
        "Voter ID": 5

    }

    available_documents = set()

    for document in documents_data["documents"]:

        if document["status"] == "Available":

            available_documents.add(document["document_name"])

    for document_name, points in document_scores.items():

        if document_name in available_documents:

            score += points

            strengths.append(f"{document_name} Available")

        else:

            missing.append(document_name)

    # -----------------------------
    # Education Scoring
    # -----------------------------

    for education in education_data["education"]:

        if education["education_level"] == "Graduation":

            if education["status"] == "Pursuing":

                score += 10

                strengths.append("Graduation Pursuing")

            elif education["status"] == "Completed":

                score += 15

                strengths.append("Graduation Completed")

    # -----------------------------
    # Cap score at 100
    # -----------------------------

    score = min(score, 100)

    return {

        "status": "success",

        "eligibility_score": score,

        "strengths": strengths,

        "missing": missing

    }

def get_personalized_recommendations() -> dict:
    """
    Generate personalized recommendations based on
    user profile, education and available documents.
    """

    profile = get_user_profile()
    education = get_user_education()
    documents = get_user_documents()

    recommendations = []

    available_documents = {

        doc["document_name"]

        for doc in documents["documents"]

        if doc["status"] == "Available"

    }

    # ----------------------------------------------------
    # Student Recommendations
    # ----------------------------------------------------

    for record in education["education"]:

        if (
            record["education_level"] == "Graduation"
            and record["status"] == "Pursuing"
        ):

            recommendations.append({

                "title": "National Scholarship Portal",

                "reason": "You are currently pursuing Graduation."

            })

            recommendations.append({

                "title": "PM Internship Scheme",

                "reason": "You are currently pursuing Graduation."

            })

            recommendations.append({

                "title": "Skill India",

                "reason": "Useful for improving employability."

            })

    # ----------------------------------------------------
    # Jharkhand
    # ----------------------------------------------------

    if profile.get("state") == "Jharkhand":

        recommendations.append({

            "title": "eKalyan Jharkhand",

            "reason": "Available for eligible students of Jharkhand."

        })

    # ----------------------------------------------------
    # Passport
    # ----------------------------------------------------

    if "Passport" not in available_documents:

        recommendations.append({

            "title": "Passport",

            "reason": "Useful for higher education, travel and jobs abroad."

        })

    return {

        "status": "success",

        "recommendations": recommendations

    }

def get_dashboard_insights() -> dict:
    """
    Generate dashboard insights for the current user.
    """

    documents = get_user_documents()
    education = get_user_education()
    score = calculate_eligibility_score()
    recommendations = get_personalized_recommendations()

    total_documents = len(documents["documents"])

    available = sum(
        1
        for document in documents["documents"]
        if document["status"] == "Available"
    )

    missing = total_documents - available

    profile_completion = min(
        100,
        score["eligibility_score"]
    )

    return {

        "status": "success",

        "documents_available": available,

        "documents_total": total_documents,

        "missing_documents": missing,

        "eligibility_score": score["eligibility_score"],

        "profile_completion": profile_completion,

        "recommendations": len(
            recommendations["recommendations"]
        )

    }