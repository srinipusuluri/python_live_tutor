r"""Python Zero-to-Practice | A3 AI projects | Lesson 30: 30. Simple AI Agent

Build an agent that decides which tool to call (a calculator or a date
utility), runs it, and uses the result to answer. This is the core loop behind
many AI agents.

Run:  python A3_30_simple_ai_agent.py

Expected output:
    Example output:
    15% of 240 is 36, and today's date is 2026-12-09.
"""

# pip install openai
# Requires: OPENAI_API_KEY in your environment
# An agent is a model that can use tools you give it
import datetime
import json
from openai import OpenAI

client = OpenAI()
MODEL = "gpt-4o-mini"

# Tool 1: do arithmetic
def calculator(expression):
    allowed = set("0123456789+-*/(). ")
    # Only allow math characters, because eval can run code
    if not set(expression) <= allowed:
        return "Error: only numbers and + - * / ( ) are allowed"
    return str(eval(expression, {"__builtins__": {}}, {}))

# Tool 2: tell today's date
def today():
    return datetime.date.today().isoformat()

# Match each tool name to its Python function
TOOLS = {"calculator": calculator, "today": today}
# Describe the tools so the model knows when to use them
tool_specs = [
    {"type": "function", "function": {
        "name": "calculator", "description": "Evaluate a basic arithmetic expression",
        "parameters": {"type": "object", "properties": {"expression": {"type": "string"}}, "required": ["expression"]}}},
    {"type": "function", "function": {
        "name": "today", "description": "Get today's date",
        "parameters": {"type": "object", "properties": {}}}},
]

# The agent loop: think, use a tool, repeat
def run_agent(question):
    messages = [{"role": "system", "content": "Use the tools when they help."},
                {"role": "user", "content": question}]
    for _ in range(5):                                      # limit the number of steps
        # Ask the model what to do next
        reply = client.chat.completions.create(model=MODEL, messages=messages, tools=tool_specs).choices[0].message
        # No tool needed means we have the answer
        if not reply.tool_calls:
            return reply.content                            # final answer
        messages.append(reply)
        # Run each requested tool and send back the result
        for call in reply.tool_calls:
            arguments = json.loads(call.function.arguments or "{}")
            result = TOOLS[call.function.name](**arguments)
            messages.append({"role": "tool", "tool_call_id": call.id, "content": result})
    return "Stopped: too many steps"

# Try a question that needs both tools
print(run_agent("What is 15% of 240, and what is today's date?"))
