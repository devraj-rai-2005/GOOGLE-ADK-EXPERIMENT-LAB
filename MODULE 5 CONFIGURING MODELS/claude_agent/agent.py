from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm
import os


# --- Example Agent using Anthropic's Claude Haiku (non-Vertex) ---
# (Requires ANTHROPIC_API_KEY)

claude_model=LiteLlm(model="anthropic/claude-3-haiku-20240307" , api_key = os.getenv("ANTHROPIC_API_KEY"))


root_agent = LlmAgent(
    model= claude_model , 
    name="claude_direct_agent",
    instruction="You are an assistant powered by Claude Haiku.",
    # ... other agent parameters
)