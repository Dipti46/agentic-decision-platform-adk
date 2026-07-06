 # Project entry point (ADK Runner)

import asyncio

from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

from config import APP_NAME, USER_ID, SESSION_ID
from orchestrator_agent import root_agent


async def chat():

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

    print("\n========== CitizenAI ==========")
    print("Type 'exit' to quit.\n")

    while True:

        user_input = input("You : ")

        if user_input.lower() == "exit":
            break

        print("\nCitizenAI :\n")

        async for event in runner.run_async(
            user_id=USER_ID,
            session_id=SESSION_ID,
            new_message=types.Content(
                role="user",
                parts=[
                    types.Part(text=user_input)
                ],
            ),
        ):

            if event.is_final_response():

                if event.content:

                    for part in event.content.parts:

                        if hasattr(part, "text") and part.text:
                            print(part.text)

        print()


if __name__ == "__main__":
    asyncio.run(chat())