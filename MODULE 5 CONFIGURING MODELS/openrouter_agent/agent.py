import os
from google.adk.agents.llm_agent import LlmAgent
from google.adk.models import LiteLlm


open_router_model = LiteLlm(model="openrouter/openrouter/free" , api_key = os.getenv("OPENROUTER_API_KEY"))

root_agent = LlmAgent(
    model=open_router_model,
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction='Answer user question without giving a unwanted stuffs',
)
