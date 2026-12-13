from openai import OpenAI
from dotenv import load_dotenv
import os
from tools import get_current_time, roll_dice, generate_password
from tool_manager import execute_tool
from tools import read_text_file

load_dotenv()

client = OpenAI(
    api_key=os.getenv("API_KEY"),
    base_url=os.getenv("BASE_URL")
)

print("="*40)
print("RitDevOps AI Agent")
print("="*40)

roles = {
    "1":"You are an interviewer ask one question at a time when user responds give them feedbacks and review.",
    "2":"You are a career coach, ask one question at a time when user responds give them feedbacks and review.",
    "3":"You are a mentor, ask one question at a time when user responds give them feedbacks and review.",  
    "4":"You are a teacher, ask one question at a time when user responds give them feedbacks and review.",
    "5":"You are a friend, ask one question at a time when user responds give them feedbacks and review.",
}

user_choice = input("Choose a role (1-5):\n1. Interviewer\n2. Career Coach\n3. Mentor\n4. Teacher\n5. Friend\nYour choice: ")


msg = [
    {
        "role":"system",
        "content": roles.get(user_choice, "You are an assistant. Help the user with their queries.")  # second argument is the default value if user enters some number which is not in the list of roles
    }
    ]  # list of conversations , with the system prompt 

print("Hello! I am ready to help you")
print("\nType 'exit' or 'quit' to end the conversation.")

while True:
    user_input = input("\nYou: ")
    
    tool_output = execute_tool(user_input)
    if tool_output is not None:
        print(tool_output)
        continue

    msg.append({
        "role": "user",
        "content": user_input
    })
    
    if user_input.lower() in ["exit", "quit"]:
        print("Exiting the AI Agent. Goodbye!")
        break
    
    text=user_input.lower()
    if text.startswith("summarize"):
        filename = user_input[10:].strip()
        file_content = read_text_file(
            "data/"+filename
            )    
        prompt=f"Summarize the following text:\n{file_content}"
        msg.append({
            "role": "user",
            "content": prompt
        })
    elif text.startswith("ask"):
        filename = user_input[4:].strip()
        file_content = read_text_file(
            "data/"+filename
        )
        prompt=f"Ask questions based on the following text:\n{file_content}"
        msg.append({
            "role": "user",
            "content": prompt
        })
    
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