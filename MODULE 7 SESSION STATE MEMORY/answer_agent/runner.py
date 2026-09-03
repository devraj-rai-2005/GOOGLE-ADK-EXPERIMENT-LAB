from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
from agent import  root_agent

from dotenv import load_dotenv
load_dotenv()


sessions_service_in_memory = InMemorySessionService()

initial_state = {
    "name": "dev",
    "data":'''
    I am dev, having a one and half year experience as a Data Scientist..
    I Love to study AI & ML , and my favourite work is Making a MUlti Agent System.
    '''
}

APP_NAME = "Answer Agent"
USER_ID = "dolly"
SESSION_ID = 'dolly_session'  # str(uuid.uuid4())  # Use a unique session ID in production


import asyncio

async def main():
    current_session = await sessions_service_in_memory.create_session(
        session_id=SESSION_ID,
        user_id=USER_ID,
        app_name=APP_NAME,
        state=initial_state
    )

    print(f"Session created with ID: {SESSION_ID}")
    
    

    created_sessions = await(sessions_service_in_memory.list_sessions(
        user_id=USER_ID,
        app_name=APP_NAME))
    print(f"Created sessions: {created_sessions}")



    runner = Runner(
        agent = root_agent,
        session_service = sessions_service_in_memory,
        app_name= APP_NAME
    )


    new_message = types.Content(
        role = 'user',
        parts = [types.Part(text='The user Love?')]
    )


    for event in runner.run(
        user_id=USER_ID,
        session_id=SESSION_ID,
        new_message=new_message,
    ):
        if event.is_final_response():
            if event.content and event.content.parts:
                print("Final response:", event.content.parts[0].text)



asyncio.run(main())