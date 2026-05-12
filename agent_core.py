import json
import datetime
import traceback
import math
import re
import sys
import io
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

# Initialize client inside a function to avoid module-level errors
def get_client():
    api_key = os.environ.get("GROQ_API_KEY")
    print(f"DEBUG KEY: '{api_key}'")  # add this line temporarily
    if not api_key:
        raise ValueError("GROQ_API_KEY not found. Check your .env file.")
    return Groq(api_key=api_key)

def call_llm(prompt):
    client = get_client()  # create client here, not at module level
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": "You are ASTRA, an autonomous agent that solves tasks step-by-step using tools."
            },
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content

# ───────────────────────── TOOLS ───────────────────────── #

def tool_calculator(expr):
    try:
        return str(eval(expr, {"__builtins__": {}}, math.__dict__))
    except Exception as e:
        return str(e)


def tool_code_executor(code):
    old_stdout = sys.stdout
    sys.stdout = io.StringIO()
    try:
        exec(code)
        return sys.stdout.getvalue()
    except Exception as e:
        return str(e)
    finally:
        sys.stdout = old_stdout


def tool_web_search(query):
    import urllib.request
    import json

    url = "https://api.duckduckgo.com/?q=" + query + "&format=json"
    data = json.loads(urllib.request.urlopen(url).read().decode())

    return data.get("AbstractText") or "No result found"


TOOL_MAP = {
    "calculator": lambda x: tool_calculator(x["expression"]),
    "code_executor": lambda x: tool_code_executor(x["code"]),
    "web_search": lambda x: tool_web_search(x["query"]),
}


# ───────────────────────── AGENT ───────────────────────── #

class AutonomousAgent:

    SYSTEM_PROMPT = """
You are ASTRA, an autonomous AI agent.

RULES:
- Think step by step
- Use tools when needed

TOOL FORMAT:
USE TOOL: tool_name {"param":"value"}

FINAL OUTPUT FORMAT:
FINAL ANSWER: <answer>
"""

    def __init__(self, api_key=None, max_steps=8):
        self.max_steps = max_steps
        self.trace = []
        self.result = ""

    def log(self, t, msg):
        self.trace.append({
            "type": t,
            "text": msg,
            "time": datetime.datetime.now().strftime("%H:%M:%S")
        })

    def run_streaming(self, task):

        messages = [{"role": "user", "content": task}]

        for _ in range(self.max_steps):

            response = call_llm(self.SYSTEM_PROMPT + "\n\nTASK:\n" + task)

            self.log("think", response)

            # FINAL ANSWER
            if "FINAL ANSWER" in response:
                self.result = response
                self.log("done", response)
                yield self.trace
                return

            # TOOL PARSING
            match = re.search(r"USE TOOL:\s*(\w+)\s*(\{.*\})", response)

            if match:
                tool = match.group(1)

                try:
                    tool_input = json.loads(match.group(2))
                except:
                    tool_input = {}

                self.log("tool", f"{tool} {tool_input}")

                fn = TOOL_MAP.get(tool)

                if fn:
                    try:
                        out = fn(tool_input)
                    except Exception as e:
                        out = str(e)
                else:
                    out = "Unknown tool"

                self.log("tool", f"result: {out}")

                messages.append({"role": "assistant", "content": response})
                messages.append({"role": "user", "content": f"Tool result: {out}"})

                yield self.trace
                continue

            messages.append({"role": "assistant", "content": response})
            messages.append({"role": "user", "content": "Continue"})

            yield self.trace

        self.result = "Max steps reached"
        self.log("done", self.result)
        yield self.traceT