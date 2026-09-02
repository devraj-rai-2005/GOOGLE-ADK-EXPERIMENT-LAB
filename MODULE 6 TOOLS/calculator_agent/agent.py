from google.adk.agents.llm_agent import LlmAgent


def calculator(num1: float, num2: float, operation: str) -> float:
    """
    Performs a calculation on two numbers.

    Args:
        num1: First number.
        num2: Second number.
        operation: Operation to perform: add, subtract, multiply, or divide.

    Returns:
        The calculated result.
    """

    if operation == "add":
        return num1 + num2

    elif operation == "subtract":
        return num1 - num2

    elif operation == "multiply":
        return num1 * num2

    elif operation == "divide":
        if num2 == 0:
            return "Error: Cannot divide by zero."
        return num1 / num2

    else:
        return "Error: Invalid operation."
    
    

    

root_agent = LlmAgent(
    model='gemini-3.7-flash',
    name='calculator_agent',
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge',
    tools=[calculator]
)