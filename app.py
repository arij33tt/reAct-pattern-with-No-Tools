import json
from groq import Groq


# ============================
#  LLM 
# ============================

# client = GROQ API KEY


#============================
# tools
# ===========================

def get_weather(city:str):
    
    return f"the weather of {city} is 31 dig. Sunny"


def calculator(expression):
    try:
        return str(eval(expression))
    except Exception as e:
        return str(e)

TOOLS= {"weather":get_weather,"calculator":calculator}

SYSTEM_PROMPT = """
You are a ReAct Agent.

Available tools:

1. weather(city)
   Description: Get weather of a city.

2. calculator(expression)
   Description: Solve mathematical expressions.

Rules:

1. Think before acting.
2. Use one tool at a time.
3. Return ONLY JSON.
4. Never explain outside JSON.

If a tool is required:
{
    "thought":"reason",
    "action":"weather",
    "action_input":"Delhi"
}
If you know the final answer:
{
    "thought":"reason",
    "final_answer":"..."
}
"""



question = "What is the weather of Gurgaon and slve 2+2 "

history = f"User: {question}\n"

print(history)

while True:
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role":"system",
                "content":SYSTEM_PROMPT
            },{
                "role":"user",
                "content":history
            }
        ]
    )
    
    llm_output = response.choices[0].message.content   
    print("\n========== LLM ==========")
    print(llm_output)
    parsed = json.loads(llm_output)
    # -----------------------
    # Finished?
    # -----------------------
    if "final_answer" in parsed:

        print("\n========== FINAL ==========")
        print(parsed["final_answer"])
        break
    # -----------------------
    # Execute Tool
    # -----------------------
    action = parsed["action"]
    action_input = parsed["action_input"]
    tool = TOOLS[action]
    observation = tool(action_input)
    print("\n========== TOOL ==========")
    print(observation)
   
    history += f"""

Thought:
{parsed['thought']}

Action:
{action}

Action Input:
{action_input}

Observation:
{observation}

"""