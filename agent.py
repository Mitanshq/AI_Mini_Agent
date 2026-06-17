from memory import get_recent_memory, add_interaction
from google import genai
from config import API_KEY
import json
from weather_tool import get_weather

client = genai.Client(
    api_key=API_KEY
)

def get_system_prompt():

    return """
You are an AI assistant.

You have access to one tool:

weather(city)

IMPORTANT:

If the user asks about weather or temperature,
return ONLY valid JSON.

Example:

{
    "tool": "weather",
    "city": "Mumbai"
}

Do not explain.

Do not add markdown.

Do not add extra text.

For non-weather questions,
answer normally.
"""

def build_context(user_msg):
    history = get_recent_memory()
    
    prompt = get_system_prompt() + "\n\n"
    
    for interaction in history:
        prompt += (
            f"User: {interaction['user']}\n"
            f"Assistant: {interaction['assistant']}\n\n"
        )
        
    prompt += f"User: {user_msg}"
    
    return prompt

def extract_json(text):
    text = text.strip()
    
    try:
        return json.loads(text)
    except:
        return None
    
def is_tool_request(response_text):
    data = extract_json(response_text)
    
    if not data:
        return False
    
    return(
        isinstance(data, dict) and
        'tool' in data
    )
    
def execute_tool(tool_Req):
    tool_name = tool_Req.get("tool")
    if tool_name == 'weather':
        city = tool_Req.get('city')
        
        if not city:
            return {"error": "enter city name"}
        
        return get_weather(city)

def ask_gemini(msg: str):
    try: 
        prompt = build_context(msg)
        response = client.models.generate_content(
            model='gemini-2.5-flash-lite',
            contents=prompt
        )
        answer = response.text
        
        if is_tool_request(answer):
            toolrequest = extract_json(answer)
            
            toolres = execute_tool(toolrequest)
            
            final_prompt = f"""
User Question:
{msg}

Tool Result:
{json.dumps(toolres, indent=2)}

Using only the tool result,
answer the user's question naturally.
"""
            final_response = (
                client.models.generate_content(
                    model="gemini-2.5-flash-lite",
                    contents=final_prompt
                )
            )
            answer = final_response.text
            
        add_interaction(msg, answer)
        
        return answer
    
    except Exception as e:
        return f"Error: {str(e)}"
    
