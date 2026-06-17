from calci import calci
from agent import ask_gemini
from extractor import extract_information

calc_keywords = [
        'calculate', 'calc', 'calci', 'eval', 'evaluate',
        'add', 'sub', 'subtract',
        'mul', 'multiply',
        'div', 'divide'
    ]

run = True

while run:
    user_input = input("You: ")
    
    if user_input == 'exit':
        run = False

    elif any(keyword in user_input.lower() for keyword in calc_keywords):

        temp = []

        for ch in user_input:
            if ch.isdigit() or ch in '+-*/x()':
                temp.append(ch)

        expr = ''.join(temp).replace('x', '*')

        try:
            res = calci(expr)
            print("Bot:", res)
        except Exception as e:
            print("Bot: Invalid expression")
    
    elif user_input.startswith("/extract"):

        text = (
            user_input
            .replace("/extract", "", 1)
            .strip()
        )

        result = extract_information(text)

        print(result)
    
    else:
        print(ask_gemini(user_input))