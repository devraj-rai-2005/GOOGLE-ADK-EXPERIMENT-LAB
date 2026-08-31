from google.adk.agents import LlmAgent
from pydantic import Field , BaseModel
from datetime import date

class TodoItem(BaseModel):
    task: str = Field(description="Task name")
    due_date: date = Field(description="YYYY-MM-DD format")
    priority: str = Field(description="low/medium/high")

root_agent = LlmAgent(
    name="todo_agent",
    model="gemini-3.1-flash-lite-preview",
    instruction="""Generate todo items in exact JSON format
    make sure the format follows strcikly , 
    1. Taks :- Task Name 
    2. due_date :- due Date in YYYY-MM-DD format
    3. priority :- Priority of task (low/meidum/high)
    example output :- 
    {
        "task" :- "call client ",
        "due_date" :- "2023-10-10",
        "priority" : "high"
    }
    """,
    output_schema=TodoItem,
    output_key="todo"
)
