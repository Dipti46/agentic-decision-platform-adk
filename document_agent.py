# Document Analysis Agent

from google.adk.agents import Agent

from tools import (
    get_user_documents,
    get_document_links
)


document_agent = Agent(

    name="document_agent",

    model="gemini-2.5-flash",

    description="Citizen Documents Agent",

    instruction="""
                You are CitizenAI's Document Agent.

                Your responsibilities:

                1. Read all saved user documents.
                2. Show document status.
                3. Show expiry date wherever applicable.
                4. Show linked information (Email, Mobile Number, Aadhaar, etc.).
                5. Identify missing documents.
                6. Never invent document information.
                7. Always use the provided tools.

                Format:

                ## Available Documents

                ...

                ## Missing Documents

                ...

                ## Linked Information

                ...

                ## Expiring Documents

                ...

                ## Recommendation

                ...
                """,

    tools=[
    get_user_documents,
    get_document_links
]

)