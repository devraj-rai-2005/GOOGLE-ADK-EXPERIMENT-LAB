from google.adk.agents.llm_agent import LlmAgent

root_agent = LlmAgent(
    model='gemini-3.1-flash-lite-preview',
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge',
)