from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("API_KEY"),
    base_url=os.getenv("BASE_URL")
)

print("="*40)
print("RitDevOps AI Agent")
print("="*40)

msg = []  # list of conversations 

while True:
    user_input = input("\nYou: ")
    
    msg.append({
        "role": "user",
        "content": user_input
    })
    
    if user_input.lower() in ["exit", "quit"]:
        print("Exiting the AI Agent. Goodbye!")
        break
    
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),   
        messages=msg
    )
    ai_response = response.choices[0].message.content
    msg.append({
        "role": "assistant",
        "content": ai_response
    })
    
    print("----------------Conversation History----------------")
    for message in msg:
        print(message ["role"].capitalize() + ":", message["content"])
    print("----------------------------------------------------")
    
    print("\nAI Agent:", ai_response)