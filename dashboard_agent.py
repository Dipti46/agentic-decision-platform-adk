from google.adk.agents import Agent

from tools import (
    get_user_documents,                
    get_dashboard_insights
)


dashboard_agent = Agent(

    name="dashboard_agent",

    model="gemini-2.5-flash",

    description="Dashboard Summary Agent",

    instruction="""
                You are CitizenAI's Dashboard Agent.

                Your job is to generate an intelligent dashboard summary.

                Always use the available tools.

                Your responsibilities:

                1. Show document statistics.
                2. Show profile completion.
                3. Show eligibility score.
                4. Show number of personalized recommendations.
                5. Show missing documents.
                6. Suggest one next best action.
                7. Never hallucinate.
                8. Use only tool-generated information.

                Response Format

                # Dashboard Summary

                ## Profile Completion

                ...

                ## Eligibility Score

                ...

                ## Documents

                ...

                ## Missing Documents

                ...

                ## Personalized Recommendations

                ...

                ## Next Best Action

                ...
                """,

    tools=[
        get_user_documents,
        get_dashboard_insights
    ]

)