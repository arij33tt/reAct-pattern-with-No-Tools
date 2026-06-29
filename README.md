# ReAct Agent with Groq API

A Python implementation of a **ReAct (Reasoning and Acting) Agent** that uses the Groq API to intelligently reason through problems and execute actions using available tools.

## Overview

This agent implements the ReAct pattern, which enables Large Language Models (LLMs) to:
- **Think** before acting (reasoning step)
- **Act** by selecting and using appropriate tools
- **Observe** the results of actions
- **Iterate** until reaching a final answer

The agent processes natural language queries and dynamically chooses from available tools to gather information or perform calculations needed to answer user questions.

## Features

- 🧠 **LLM-Powered Reasoning**: Uses Groq's `llama-3.3-70b-versatile` model for intelligent decision-making
- 🛠️ **Tool Integration**: Extensible tool system for adding new capabilities
- 🔄 **Iterative Loop**: Automatically iterates between thinking and acting until a final answer is reached
- 📍 **Weather Tool**: Retrieves weather information for specified cities
- 🧮 **Calculator Tool**: Evaluates mathematical expressions
- 📋 **JSON-Based Communication**: Uses structured JSON format for LLM output parsing

## Prerequisites

- Python 3.7+
- Groq API key
- Required Python package: `groq`

## Installation

1. Clone or download this project
2. Install the required dependencies:

```bash
pip install groq
```

3. Set up your Groq API key as an environment variable:

```bash
export GROQ_API_KEY="your-api-key-here"
```

Or directly initialize the Groq client in the code with your API key.

## Usage

### Basic Setup

1. Update the Groq client initialization in `app.py`:

```python
client = Groq(api_key="your-groq-api-key")
```

2. Modify the query as needed:

```python
question = "What is the weather of Gurgaon and solve 2+2"
```

3. Run the application:

```bash
python app.py
```

### Example Query

```python
question = "What is the weather of Gurgaon and solve 2+2"
```

**Expected Flow:**
- Agent thinks about the question
- Agent identifies two required tools: `weather` and `calculator`
- Agent calls `weather("Gurgaon")` and `calculator("2+2")`
- Agent compiles results into a final answer

## Available Tools

### 1. Weather Tool
```python
def get_weather(city: str) -> str
```
- **Description**: Retrieves weather information for a specified city
- **Parameters**: 
  - `city` (str): City name
- **Returns**: Weather information as string

### 2. Calculator Tool
```python
def calculator(expression: str) -> str
```
- **Description**: Evaluates mathematical expressions
- **Parameters**:
  - `expression` (str): Mathematical expression (e.g., "2+2", "10*5")
- **Returns**: Result or error message as string

## Output Format

The LLM outputs structured JSON responses following two patterns:

### Action Step
```json
{
    "thought": "I need to get weather for Gurgaon",
    "action": "weather",
    "action_input": "Gurgaon"
}
```

### Final Answer
```json
{
    "thought": "I have all the information needed",
    "final_answer": "The weather in Gurgaon is 31 degrees. Sunny. 2+2 equals 4."
}
```

## System Prompt

The agent operates under the ReAct system prompt which enforces:
- Thinking before acting (Chain of Thought reasoning)
- One tool at a time
- JSON-only responses
- Clear distinction between action and final answer phases

## Architecture

```
User Query
    ↓
LLM Processing (with ReAct prompt)
    ↓
JSON Parser
    ↓
Has final_answer? → Yes → Output & Exit
    ↓ No
Execute Tool
    ↓
Add Observation to History
    ↓
(Loop back to LLM Processing)
```

## Customization

### Adding New Tools

1. Define your tool function:
```python
def your_tool(input_param):
    # Your implementation
    return result
```

2. Add it to the TOOLS dictionary:
```python
TOOLS = {
    "weather": get_weather,
    "calculator": calculator,
    "your_tool": your_tool
}
```

3. Update the SYSTEM_PROMPT with tool documentation

### Modifying Tool Behaviors

Edit the existing tool functions to customize their behavior. For example, the weather tool can be connected to a real weather API (OpenWeatherMap, WeatherAPI, etc.) instead of returning mock data.

## Performance Notes

- The calculator tool uses Python's `eval()` - use with caution and sanitize inputs in production
- The weather tool currently returns mock data - integrate with a real API for production use
- Large queries may require multiple iterations

## Troubleshooting

| Issue | Solution |
|-------|----------|
| "GROQ_API_KEY not found" | Set your Groq API key as environment variable or in code |
| JSON parsing errors | Ensure LLM output is valid JSON following the specified format |
| Tool not found | Check tool name matches exactly in TOOLS dictionary |
| Infinite loop | Add max iteration counter to prevent infinite loops |

## Future Enhancements

- [ ] Add real weather API integration (OpenWeatherMap, WeatherAPI)
- [ ] Implement max iteration limit to prevent infinite loops
- [ ] Add logging and debugging capabilities
- [ ] Support for more complex tools (web search, file operations, etc.)
- [ ] Error handling and recovery mechanisms
- [ ] Performance monitoring and optimization

## License

This project is open source and available for educational and personal use.

## References

