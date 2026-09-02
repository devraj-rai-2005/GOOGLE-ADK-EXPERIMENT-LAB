from google.adk.agents import LlmAgent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
from google.adk.tools.agent_tool import AgentTool





##  Temprature Tool

def convert_temperature(value: float, unit_from: str, unit_to: str = "C") -> dict:
    """Convert temperatures. Args: value; unit_from in ['C','F']; unit_to in ['C','F'] (optional, default 'C'). Returns dict."""
    if unit_from == unit_to:

        return {"status": "ok", "result": value}
    if unit_from == "C" and unit_to == "F":
        return {"status": "ok", "result": (value * 9/5) + 32}
    if unit_from == "F" and unit_to == "C":
        return {"status": "ok", "result": (value - 32) * 5/9}
    return {"status": "error", "error_message": "Unsupported units"}



###  Web Reasearcher Tool By the Tool Agent 
web_researcher = LlmAgent(model="gemini-3.1-flash-lite-preview", name="WebResearcher", instruction="Search + summarize on a topic.")




###  Math Solver Tool By the Tool Agent 
math_solver = LlmAgent(
    model="gemini-3.1-flash-lite-preview", 
    name="MathSolver", 
    instruction="Do accurate calculations."
 )


## Coding Agent

coding_agent = LlmAgent(
    model="gemini-3.1-flash-lite-preview",
    name='CodeAgent',
    instruction="""
    You're a specialist in Code Execution
    """,
)



root_agent = LlmAgent(
    model="gemini-3.1-flash-lite-preview",
    name="unit_helper",
    instruction=(
        "Use the convert_temperature tool for conversions. If tool returns status=error, explain why."
    ),
    tools=[convert_temperature , AgentTool(web_researcher) , AgentTool(math_solver)  , AgentTool(coding_agent)]
)