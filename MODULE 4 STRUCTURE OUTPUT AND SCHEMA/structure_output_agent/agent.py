from google.adk.agents.llm_agent import Agent


from pydantic import BaseModel, Field

class CapitalOutput(BaseModel):
    capital: str = Field(description="The capital of the country.")


root_agent = Agent(
    model='gemini-3.1-flash-lite-preview',
    name='root_agent',
    description= """You are a Capital Information Agent. Given a country, respond ONLY with a JSON object containing the capital. Format: {"capital": "capital_name"}""",
    instruction='Answer user questions to the best of your knowledge',
)


