import os 
import json

MEMORY_FILE = 'data/memory.json'

def load_memory():
    
    try:
        if not os.path.exists(MEMORY_FILE):
            return []
        
        with open(MEMORY_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
        
    except Exception:
        return []
    
def save_memory(memory):
    with open(MEMORY_FILE, 'w', encoding='utf-8') as f:
        json.dump(memory, f, indent=4)
        
def add_interaction(user_msg, bot_msg):
    memory = load_memory()
    
    memory.append({
        'user': user_msg,
        'assistant': bot_msg
    })
    
    memory = memory[-10:]
    save_memory(memory)
    
def get_recent_memory():
    return load_memory()