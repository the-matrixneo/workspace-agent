import asyncio
from dotenv import load_dotenv
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
from question_answering_agent import question_answering_agent
import uuid

load_dotenv()

async def main():
    session_services_stateful = InMemorySessionService()
    initial_state = {
        "user_name": "Dakshata",
        "user_preferences": """
        I participate in hackathons, love coding in Python, enjoy cricket and watching tech videos.
        I love listening Hip-Hop music. 
        My favorite food is momos. 
        My favorite YT channel is the-matrixneo.   
        """
    }

    APP_NAME = "the-matrixneo bot"
    USER_ID = "Dakshata"
    SESSION_ID = str(uuid.uuid4())


    stateful_session = await session_services_stateful.create_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        session_id=SESSION_ID,
        state=initial_state,
    )
    print("created new session:")
    print(f"\tSession Id:{SESSION_ID}")

    runner = Runner(
        agent=question_answering_agent,
        app_name=APP_NAME,
        session_service=session_services_stateful,
    )

    new_message = types.Content(
        role="user", 
        parts=[types.Part(text="What is Dakshata favourite food?")]
    )


    for event in runner.run(
        user_id=USER_ID,
        session_id=SESSION_ID,
        new_message=new_message,
    ):
        if event.is_final_response():
            if event.content and event.content.parts:
                print(f"Final response:{event.content.parts[0].text}")
                
    print("==== Session Event Exploration ====")
    session = await session_services_stateful.get_session(
        app_name=APP_NAME, user_id=USER_ID, session_id=SESSION_ID
    )
    print("=== Final Session State ===")
    for key, value in session.state.items():
        print(f"{key}: {value}")

if __name__ == "__main__":
    asyncio.run(main())
