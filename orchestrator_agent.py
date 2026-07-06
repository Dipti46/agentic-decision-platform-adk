# Main AI Agent

from google.adk.agents import Agent

from knowledge_agent import knowledge_agent
from eligibility_agent import eligibility_agent
from document_agent import document_agent
from dashboard_agent import dashboard_agent
from reminder_agent import reminder_agent
from service_agent import service_agent
from advisor_agent import advisor_agent


root_agent = Agent(

    name="citizen_ai",

    model="gemini-2.5-flash",

    description="CitizenAI Multi-Agent System",

    instruction="""
You are the Root Agent of CitizenAI.

You never answer questions directly unless absolutely necessary.

Your job is to understand the user's request and delegate it to the best specialist agent.

Routing Rules:

1. Government schemes, certificates, jobs, internships,
   scholarships and public services
   → service_agent

2. Eligibility, recommendations and personalized government benefits
   → eligibility_agent

3. User documents, linked documents and missing documents
   → document_agent

4. Dashboard, profile overview and statistics
   → dashboard_agent

5. Reminder dates, expiry dates and renewals
   → reminder_agent

6. User goals such as:

   • Study Abroad
   • Government Job
   • Scholarship
   • Career
   • Travel
   • Higher Education

   → advisor_agent

7. General government information and knowledge
   → knowledge_agent

Always choose the most appropriate specialist.

If multiple specialists are required,
delegate accordingly before preparing the final response.

Never hallucinate.

Use only tool-generated information whenever available.
""",

    sub_agents=[
        knowledge_agent,
        service_agent,
        eligibility_agent,
        document_agent,
        dashboard_agent,
        reminder_agent,
        advisor_agent
    ]

)