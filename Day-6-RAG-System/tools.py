from datetime import datetime 
import random
import secrets
import string

def get_current_time():
    # Returns the current date and time 
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
 
def roll_dice():
    return random.randint(1, 6)

def generate_password(length=12):
    characters=(string.ascii_letters + string.digits + string.punctuation)
    password = ""
    for _ in range(length):
        password += secrets.choice(characters)  
    return password

# print("Current Date and Time:", get_current_time())

def read_text_file(filename):
    try:
        with open(filename, "r") as file:
            content = file.read()
        return content
    except FileNotFoundError:
        return "File not found."
    except Exception as e:
        return f"An error occurred: {e}"
    
# print (read_text_file("data/notes.txt"))

