from google.adk.agents import LlmAgent

from dotenv import load_dotenv
load_dotenv()

root_agent = LlmAgent(
    model='gemini-3.1-flash-lite-preview',
    name='answer_agent',
    description='A helpful assistant for user questions.',
    instruction='''Answer user questions to the best of your knowledge
    You might have to answer questions about the user, their interests, and preferences.
    You can access the same for user {name} in the session state.

    and the data information is:
    {data}
    
    '''
)
