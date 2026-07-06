# Streamlit UI

import streamlit as st

from database import (
    fetch_all,
    get_all_documents,
    update_document,
    get_document_links,
    get_education_records,
    update_education_record,
    get_user_profile,
    update_user_profile
)
                
import asyncio
import os

from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

from config import APP_NAME, USER_ID, SESSION_ID
from orchestrator_agent import root_agent


if not os.getenv("GOOGLE_API_KEY"):
    st.error("GOOGLE_API_KEY not found in .env file.")
    st.stop()

async def ask_citizen_ai(question: str):

    session_service = InMemorySessionService()

    await session_service.create_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        session_id=SESSION_ID,
    )

    runner = Runner(
        app_name=APP_NAME,
        agent=root_agent,
        session_service=session_service,
    )

    final_answer = ""

    async for event in runner.run_async(
        user_id=USER_ID,
        session_id=SESSION_ID,
        new_message=types.Content(
            role="user",
            parts=[
                types.Part(text=question)
            ],
        ),
    ):

        if event.is_final_response():

            if event.content:

                for part in event.content.parts:

                    if hasattr(part, "text") and part.text:
                        final_answer += part.text

    return final_answer

st.set_page_config(
    page_title="CitizenAI",
    page_icon="🇮🇳",
    layout="wide",
    initial_sidebar_state="expanded"
)



# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
                <style>

                #MainMenu{
                visibility:hidden;
                }

                footer{
                visibility:hidden;
                }


                .block-container{
                padding-top:1.2rem;
                padding-bottom:1rem;
                }


                [data-testid="stSidebar"]{
                background:#0B2447;
                }

                [data-testid="stSidebar"] *{
                color:white;
                }

                div[data-testid="metric-container"]{
                background:white;
                padding:18px;
                border-radius:18px;
                border:1px solid #E5E7EB;
                box-shadow:0 6px 18px rgba(0,0,0,.08);
                }

                .resource-card{
                background:white;
                padding:18px;
                border-radius:18px;
                margin-bottom:18px;
                border:1px solid #ECECEC;
                box-shadow:0 5px 16px rgba(0,0,0,.08);
                }

                .hero{
                background:linear-gradient(90deg,#0B2447,#19376D);
                padding:30px;
                border-radius:22px;
                color:white;
                margin-bottom:25px;
                }

                .small{
                color:#666;
                font-size:15px;
                }
            
                .stApp{
                background:#0E1117;
                }
            
                h1{
                line-height:1.3 !important;
                padding-top:8px;
                overflow:visible !important;
                }

                h2{
                line-height:1.3 !important;
                overflow:visible !important;
                }
    
                [data-testid="stHeaderActionElements"]{
                display:none;
                }

                </style>
                """, unsafe_allow_html=True)

# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.title("🇮🇳 CitizenAI")

st.sidebar.subheader("📍 Location")

st.sidebar.subheader("🌐 Language")

selected_language = st.sidebar.selectbox(
    "Language",
    [
        "English",
        "हिन्दी",
        "বাংলা",
        "ଓଡ଼ିଆ"
    ]
)

states = [
    "All States",
    "Jharkhand",
    "Bihar",
    "Odisha",
    "Uttar Pradesh",
    "Chhattisgarh"
]

selected_state = st.sidebar.selectbox(
    "State",
    states
)

selected_level = st.sidebar.selectbox(
    "Government Level",
    [
        "All Levels",
        "Central",
        "State",
        "District",
        "Block",
        "Gram Panchayat"
    ]
)

st.sidebar.divider()

page = st.sidebar.radio(

    "Navigation",

    [

        "🏠 Dashboard",

        "👤 My Profile",

        "🤖 AI Assistant",

        "📄 My Documents",

        "🏛 Government Services"

    ]

)

# =====================================================
# DASHBOARD
# =====================================================

if page=="🏠 Dashboard":

    st.markdown(
    """
    <div class="hero">

    <h1>🇮🇳 CitizenAI</h1>

    <p style="font-size:22px;">
        Your Personal Government Assistant
    </p>

    <p>
        AI-powered personalized guidance for government services,
        schemes, certificates and citizen benefits.
    </p>

    </div>
    """,
    unsafe_allow_html=True
)

    documents=fetch_all("SELECT * FROM user_documents")

    services=fetch_all("SELECT * FROM services")

    col1,col2=st.columns(2)

    with col1:

        st.metric(

            "📄 Saved Documents",

            len(documents)

        )

    with col2:

        st.metric(

            "🏛 Government Resources",

            len(services)

        )

    st.markdown("---")

    st.subheader("🔔 Notifications")

    from datetime import datetime

    notifications = []

    today = datetime.today().date()

    for document in documents:

        # -----------------------------
        # Reminder Notifications
        # -----------------------------
        if (
            document["reminder_enabled"]
            and document["reminder_date"]
            and isinstance(document["reminder_date"], str)
            and document["reminder_date"] != 'None'
        ):

            reminder_date = datetime.strptime(
                document["reminder_date"],
                "%Y-%m-%d"
            ).date()

            if reminder_date >= today:

                notifications.append(
                    f"⏰ {document['document_name']} reminder on {reminder_date.strftime('%d %b %Y')}"
                )

        # -----------------------------
        # Missing Documents
        # -----------------------------
        if document["status"] == "Not Available":

            notifications.append(
                f"📄 {document['document_name']} is not available."
            )

    # Display

    if not notifications:

        st.success("✅ No pending notifications.")

    else:

        for notification in notifications[:6]:

            st.warning(notification)

    #if len(notifications) == 0:

        #st.success("✅ No pending notifications.")

    #else:

        #for notification in notifications[:5]:

            #st.warning(notification)    


# =====================================================
# MY PROFILE
# =====================================================

elif page == "👤 My Profile":

    st.title("👤 My Profile")

    st.caption(
        "Manage your personal information for personalized government recommendations."
    )

    profile = get_user_profile()

    if profile is None:
        st.error("User profile not found.")
        st.stop()    
    

    full_name = st.text_input(
        "Full Name",
        value=profile["full_name"] or ""
    )

    state = st.selectbox(
        "State",
        [
            "Jharkhand",
            "Bihar",
            "Odisha",
            "Uttar Pradesh",
            "Chhattisgarh"    
        ],
        index=0 if not profile["state"] else
        [
            "Jharkhand",
            "Bihar",
            "Odisha",
            "Uttar Pradesh",
            "Chhattisgarh"
        ].index(profile["state"])
    )

    age = st.number_input(
        "Age",
        min_value=0,
        max_value=120,
        value=profile["age"] or 18
    )

    annual_income = st.number_input(
        "Annual Income (₹)",
        min_value=0,
        value=int(profile["annual_income"] or 0)
    )

    education = st.text_input(
        "Highest Education",
        value=profile["education"] or ""
    )

    occupation = st.text_input(
        "Occupation",
        value=profile["occupation"] or ""
    ) 

    if st.button("💾 Save Profile"):

        update_user_profile(
            full_name,
            state,
            "",     # district
            "",     # block
            "",     # gram panchayat
            age,
            "",     # gender
            "",     # category
            annual_income,
            education,
            occupation
        )

        st.success("✅ Profile saved successfully!")       


# =====================================================
# DOCUMENTS
# =====================================================

elif page == "📄 My Documents":

    st.title("📄 My Documents")
    st.caption("Manage your government documents.")

    # Documents that support reminder and expiry

    expiry_documents = [
        "Income Certificate",
        "EWS Certificate",
        "Student ID"
    ]

    rows = get_all_documents()

    updated_documents = []

    for row in rows:

        with st.container(border=True):

            st.subheader(row["document_name"])

            links = get_document_links(row["document_name"])

            status = st.selectbox(
                "Status",
                ["Available", "Applied", "Not Available"],
                index=[
                    "Available",
                    "Applied",
                    "Not Available"
                ].index(row["status"]),
                key=f"status_{row['id']}"
            )

            if links:

                st.markdown("**Linked With**")

                for link in links:

                    st.checkbox(
                        link["link_type"],
                        value=bool(link["link_status"]),
                        disabled=True,
                        key=f"link_{link['id']}"
                    )

            show_expiry = row["document_name"] in expiry_documents

            if show_expiry:

                reminder_enabled = st.checkbox(
                    "Enable Reminder",
                    value=bool(row["reminder_enabled"]),
                    key=f"reminder_{row['id']}"
                )

                reminder_date = st.date_input(
                    "Reminder Date",
                    value=None,
                    key=f"reminder_date_{row['id']}"
                )

                expiry_date = st.date_input(
                    "Expiry Date",
                    value=None,
                    key=f"expiry_{row['id']}"
                )

            else:

                reminder_enabled = 0
                reminder_date = None
                expiry_date = None

            updated_documents.append(
                (
                    row["id"],
                    status,
                    int(reminder_enabled),
                    str(reminder_date) if reminder_enabled else None,
                    str(expiry_date)
                )
            )

    st.divider()

    st.header("🎓 Educational Details")

    education_records = get_education_records()

    updated_education = []

    for record in education_records:

        with st.container(border=True):

            st.subheader(record["education_level"])

            education_status = [
                "Completed",
                "Pursuing",
                "Not Started"
            ]

            current_status = record["status"]

            if current_status not in education_status:
                current_status = "Not Started"

            status = st.selectbox(
                "Status",
                education_status,
                index=education_status.index(current_status),
                key=f"edu_status_{record['id']}"
            )

            institution = st.text_input(
                "Institution",
                value=record["institution_name"],
                key=f"institution_{record['id']}"
            )

            board = st.text_input(
                "Board / University",
                value=record["board_or_university"],
                key=f"board_{record['id']}"
            )

            if record["education_level"] == "Graduation":

                stream = st.text_input(
                    "Branch",
                    value=record["stream"],
                    key=f"stream_{record['id']}"
                )

                cgpa = st.text_input(
                    "CGPA",
                    value=record["cgpa"],
                    key=f"cgpa_{record['id']}"
                )

            else:

                stream = record["stream"]
                cgpa = record["cgpa"]

            percentage = st.text_input(
                "Percentage",
                value=record["percentage"],
                key=f"percentage_{record['id']}"
            )

            passing_year = st.text_input(
                "Passing Year",
                value=record["passing_year"],
                key=f"passing_{record['id']}"
            )

            updated_education.append(

                (
                    record["id"],
                    institution,
                    board,
                    stream,
                    percentage,
                    cgpa,
                    passing_year,
                    status
                )

            )

    if st.button("💾 Save Changes", use_container_width=True):


        # Save Documents
        for document in updated_documents:

            update_document(
                document[0],
                document[1],
                document[2],
                document[3],
                document[4]
            )

        # Save Education
        for education in updated_education:

            update_education_record(

                education[0],
                education[1],
                education[2],
                education[3],
                education[4],
                education[5],
                education[6],
                education[7]

            )

        st.success("Documents updated successfully.")

# =====================================================
# SERVICES
# =====================================================

elif page=="🏛 Government Services":

    st.title("🏛 Government Resources")

    st.caption(
        "Browse available certificates, schemes and services."
    )

    query = "SELECT * FROM services WHERE 1=1"
    parameters = []

    if selected_state != "All States":
        query += " AND state = ?"
        parameters.append(selected_state)

    if selected_level != "All Levels":
        query += " AND government_level = ?"
        parameters.append(selected_level)

    rows = fetch_all(query, parameters)


    for row in rows:
        

        html = f"""
        <div style="background:#1E1E1E;color:white;padding:18px;border-radius:16px;margin-bottom:15px;border:1px solid #333;box-shadow:0 4px 12px rgba(0,0,0,0.08);">

        <h3 style="color:#0B2447;margin-bottom:10px;">{row['service_name']}</h3>

        <p><b>Type:</b> {row['resource_type']}</p>

        <p><b>Description:</b> {row['description']}</p>

        <p><b>Documents:</b><br>{row['required_documents']}</p>

        <p><b>Eligibility:</b><br>{row['eligibility']}</p>

        <p><b>Fee:</b> {row['fee']}</p>

        <p><b>Processing Time:</b> {row['processing_time']}</p>

        <p>
        <a href="{row['official_link']}" target="_blank"
        style="color:#1D4ED8;">
        Official Website
        </a>
        </p>

        </div>
        """
        
        with st.container(border=True):

            st.subheader(f"📄 {row['service_name']}")

            col1, col2 = st.columns(2)

            with col1:
                st.markdown(f"**📂 Type**")
                st.write(row["resource_type"])

                st.markdown("**📝 Description**")
                st.write(row["description"])

            with col2:
                st.markdown("**⏳ Processing Time**")
                st.write(row["processing_time"])

                st.markdown("**💰 Fee**")
                st.write(row["fee"])

            st.markdown("### 📑 Required Documents")

            documents = row["required_documents"].split("\n")

            for document in documents:
                st.markdown(f"- {document}")

            st.markdown("### ✅ Eligibility")

            st.write(row["eligibility"])

            if row["official_link"]:
                st.link_button(
                    "🌐 Official Website",
                    row["official_link"],
                    use_container_width=True
                )

            st.divider()

# =====================================================
# AI
# =====================================================

elif page == "🤖 AI Assistant":

    st.title("🇮🇳 CitizenAI")

    st.caption("Your Personal Government Assistant")

    st.write(
        "AI-powered personalized guidance for government services, "
        "schemes, certificates and citizen benefits."
    )

    st.info(
        "💬 Ask about government schemes, certificates, documents, "
        "eligibility, scholarships or your dashboard."
    )

    st.caption(f"🌐 Current AI Response Language: {selected_language}")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_question = st.chat_input(
    "Ask about schemes, certificates, documents or your eligibility..."
)

    if user_question:

        user_question = user_question.strip()

        if not user_question:
            st.warning("Please enter a question.")
            st.stop()

        st.session_state.messages.append(
            {
                "role": "user",
                "content": user_question
            }
        )

        with st.chat_message("user"):
            st.markdown(user_question)

        with st.chat_message("assistant"):

            placeholder = st.empty()

            placeholder.info("🧠 CitizenAI is analyzing your request...")

            with st.spinner("🧠 CitizenAI is analyzing your request..."):

                try:

                    profile = get_user_profile()

                    profile_context = f"""
                    User Profile:

                    Name: {profile["full_name"]}
                    State: {profile["state"]}
                    Age: {profile["age"]}
                    Annual Income: {profile["annual_income"]}
                    Education: {profile["education"]}
                    Occupation: {profile["occupation"]}

                    Preferred Language: {selected_language}

                    Instructions:

                    1. Always answer in the user's preferred language.
                    2. Always prioritize the user's selected state for schemes, certificates and services.
                    3. If no suitable state-level option exists, then recommend Central Government services.
                    4. Recommend only relevant schemes based on the user's profile.
                    5. Keep the response clear, practical and actionable.

                    User Question:
                    {user_question}                    
                    """                    
                    
                    answer = asyncio.run(
                        ask_citizen_ai(profile_context)
                    )

                    if not answer.strip():
                        answer = "No response received."

                    if answer:

                        st.markdown(answer)

                    else:
                        st.warning("No response received from AI.")

                    st.session_state.messages.append(
                        {
                            "role": "assistant",
                            "content": answer
                        }
                    )

                except Exception as e:

                    placeholder.error(
                        "⚠️ CitizenAI couldn't process your request. Please try again."
                    )

                    with st.expander("Technical Details"):
                        st.code(str(e))