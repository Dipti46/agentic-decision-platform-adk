# 🇮🇳 CitizenAI

> **AI-Powered Government Decision Intelligence Platform** built using **Google ADK, Gemini 2.5 Flash, Streamlit, and SQLite.**

CitizenAI is an intelligent multi-agent platform that simplifies access to government services through AI-powered decision intelligence. It helps citizens discover government schemes, verify eligibility, manage important documents, receive timely reminders, and obtain personalized recommendations through natural language conversations.

---

# 🚀 Problem Statement

Accessing government services is often challenging due to fragmented information, complex eligibility criteria, multiple official portals, and lack of awareness. CitizenAI addresses these challenges by providing a unified AI-powered assistant that delivers accurate, personalized, and actionable guidance for every citizen.

---

# ✨ Key Features

- 🤖 AI-Powered Government Assistant
- 📄 Smart Document Management
- 🎯 Personalized Eligibility Analysis
- 🏛 Government Service Discovery
- 🔔 Intelligent Document Reminders
- 📊 Dashboard Insights
- 🎓 Career & Education Guidance
- 🔍 Official Government Resources
- ⚡ Multi-Agent Decision Intelligence

---

# 🏗️ System Architecture

CitizenAI follows a collaborative multi-agent architecture powered by **Google Agent Development Kit (ADK)**.

### Specialized AI Agents

- Root Orchestrator Agent
- Knowledge Agent
- Dashboard Agent
- Document Agent
- Eligibility Agent
- Service Agent
- Reminder Agent
- Advisor Agent

Each agent is responsible for a specific task and collaboratively contributes to generating accurate, context-aware, and personalized recommendations.

---

# 🛠️ Technology Stack

### Frontend

- Streamlit

### Backend

- Python

### AI Model

- Gemini 2.5 Flash

### Agent Framework

- Google ADK

### Database

- SQLite

### Environment

- Python Dotenv

---

# 📂 Project Structure

```text
CitizenAI/
│
├── app.py
├── main.py
├── config.py
├── database.py
├── create_database.py
├── government_data.py
├── orchestrator_agent.py
├── advisor_agent.py
├── dashboard_agent.py
├── document_agent.py
├── eligibility_agent.py
├── knowledge_agent.py
├── reminder_agent.py
├── service_agent.py
├── tools.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

# ⚙️ Installation

Clone the repository:

```bash
git clone <repository-url>
cd CitizenAI
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Setup

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=YOUR_GOOGLE_API_KEY
```

---

# ▶️ Running the Project

## Step 1 — Create the SQLite Database

```bash
python create_database.py
```

This creates the required SQLite database along with the necessary tables and initial government service data.

---

## Step 2 — Launch the Streamlit Application

```bash
streamlit run app.py
```

---

## Optional: Run the Terminal Chat Interface

```bash
python main.py
```

---

# 💬 Example Queries

- Am I eligible for a government scholarship?
- Show my missing documents.
- Which government services can I apply for?
- I want to study abroad.
- Recommend internships based on my profile.
- Which documents are expiring soon?
- What certificates do I need for higher education?
- Suggest government schemes based on my profile.

---

# 🔒 Privacy

CitizenAI stores user information locally using SQLite. Personal information is processed only for generating personalized recommendations. No unnecessary user data is shared with third parties.

---

# 🚀 Future Enhancements

- 🎙️ Voice-Based Assistant
- 🌐 Multilingual Support
- 📄 OCR-Based Document Upload
- ☁️ Cloud Deployment
- 🪪 DigiLocker Integration
- 🏛 Government API Integration
- 📈 Predictive Recommendation Engine
- 📱 Mobile Application

---

# 👥 Team

**Team Name:** *[Your Team Name]*

- Dipti Oraon
- Member 2
- Member 3
- Member 4

---

# 📄 License

Developed for the **Google Cloud Agentic AI Day Hackathon**.