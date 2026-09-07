from typing import Optional
from google.adk.agents import LlmAgent
from google.adk.agents.callback_context import CallbackContext
from google.adk.models import LlmRequest, LlmResponse
from google.genai import types

# -------- Agent lifecycle --------
def before_agent_cb(callback_context: CallbackContext) -> Optional[types.Content]:
    # Example: mark a trace id for this turn
    callback_context.state["temp:trace_id"] = "trace-001"
    return None  # allow agent to run

def after_agent_cb(callback_context: CallbackContext) -> Optional[types.Content]:
    # Example: keep default; you could return Content(...) to replace final
    return None

# -------- LLM interaction --------
def before_model_cb(callback_context: CallbackContext, llm_request: LlmRequest) -> Optional[LlmResponse]:
    # Example: prepend a concise system instruction
    sys_msg = types.Content(role="system", parts=[types.Part(text="Be concise.")])
    cfg = llm_request.config or types.GenerateContentConfig()
    cfg.system_instruction = sys_msg
    llm_request.config = cfg
    # Example skip path: if you wanted to block, return an LlmResponse(...) here
    return None

def after_model_cb(callback_context: CallbackContext, llm_response: LlmResponse) -> Optional[LlmResponse]:
    # Example: keep default; you could return a modified LlmResponse
    return None

# -------- Tool execution --------
def before_tool_cb(tool, args, tool_context):
    # Example: clamp an optional 'limit' argument if present
    if isinstance(args, dict) and "limit" in args:
        args["limit"] = min(int(args["limit"]), 5)
    return None  # allow tool call

def after_tool_cb(tool, args, tool_context, tool_response):
    # Example: attach a 'source' key if tool returns a dict
    if isinstance(tool_response, dict):
        tool_response.setdefault("source", getattr(tool, "name", "tool"))
        return tool_response  # replaces tool result
    return None

callbacks_agent = LlmAgent(
    model="gemini-3.1-flash-lite-preview",
    name="callbacks_agent",
    instruction="Answer helpfully in one short paragraph.",
    before_agent_callback=before_agent_cb,
    after_agent_callback=after_agent_cb,
    before_model_callback=before_model_cb,
    after_model_callback=after_model_cb,
    before_tool_callback=before_tool_cb,
    after_tool_callback=after_tool_cb,
    tools=[]
)
print("Agent ready:", callbacks_agent.name)


root_agent = callbacks_agent