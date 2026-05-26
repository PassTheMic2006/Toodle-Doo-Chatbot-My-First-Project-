import random
import tkinter as tk
from tkinter import scrolledtext
from ChoresList import handle_ChoresList
from Motivation import handle_Motivation
from GiveAdvice import handle_GiveAdvice

# -------------------------------------------------

current_mode = "menu"  # Can be "menu" or "list"
user_tasks = []        # To store chores one by one

# -------------------------------------------------

quitKeyWords = ["quit", "exit", "done", "finished", "all good", "no", "nothing", "that's it", "no thanks"]
listKeyWords = ['to-do', 'to do', 'list', 'chores']
helpKeyWords = ['unmotivated', 'uninspired', 'help']
motiveKeyWords = ['motivation', 'inspiration', 'boost', "sad", "down"]
adviceKeyWords = ['advice', 'burnt out', 'burn out', 'unmotivated', 'uninspired', "procrastination", "overwhelmed", "stress"]
thankKeyWords = ['thank', 'thanks', 'thank you', 'thanks a bunch']
sadResponse = ["\nI'm sorry to hear that.  How would you like me to help you?" +
               "  I can give you some advice/motivation if you'd like.\n" +
               "(Please Specify If You Want Advice/Motivation)\n"]


def send_message(event=None):
    user_text = user_input_field.get()
    if not user_text:
        return

    # 1. Enable Display At the Start
    chat_display.configure(state='normal')

    chat_display.tag_configure("user_tag", foreground="green")
    chat_display.insert(tk.END, "You: " + user_text + "\n", "user_tag")

    response = main(user_text)

    if response == "Good Work Today! Thank you for using Toodle-Doo!":
        farewell = "Thank you for using Toodle-Doo! Bye! Or should I say, Toodles! :)"
        chat_display.insert(tk.END, "Toodle-Doo: " + farewell + "\n\n")
        chat_display.configure(state='disabled')
        chat_display.yview(tk.END)
        user_input_field.delete(0, tk.END)
        root.after(3000, root.destroy)
        return

    # Check For Extra Prompts
    if current_mode == "menu" and not any(word in user_text.lower() for word in quitKeyWords):
        if "?" not in response:
            response += ("\n\nLet me know if there's anything else I can help you with!" +
                         " Or type 'quit' to quit.")

    chat_display.insert(tk.END, "Toodle-Doo: " + response + "\n\n")

    # 2. Disable the display ONLY at the very end
    chat_display.configure(state='disabled')
    chat_display.yview(tk.END)
    user_input_field.delete(0, tk.END)

root = tk.Tk()
root.title("Toodle-Doo Bot: Your Next Guide to Being Productive")
root.geometry("400x500")

custom_toodle_title = tk.Label(
    root,
    text="Toodle-Doo Bot: Your Next Guide to Being Productive",
    fg="blue",
    font=("Times New Roman", 12, "bold"),
    pady=10)
custom_toodle_title.pack()

# Chat History Area
chat_display = scrolledtext.ScrolledText(root, state='disabled', wrap=tk.WORD)

chat_display.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Initial Welcome Message
chat_display.configure(state='normal')
chat_display.insert(tk.END, "Toodle-Doo: Hello, I'm Toodle-Doo! "
                            + "A chatbot tool made to help you stay productive.\n" +
                            "\nWhat would you like to do today? (Ask for Motivation, Advice, or Make a To-Do List) \n")
chat_display.configure(state='disabled')

# Input Field
user_input_field = tk.Entry(root, font=("Arial", 12))
user_input_field.pack(padx=10, pady=5, fill=tk.X)
user_input_field.bind("<Return>", send_message) # Press Enter to send

# Send Button
send_button = tk.Button(root, text="Send", command=send_message, bg="#4CAF50", fg="black", font=("Arial", 12))
send_button.pack(pady=10)

# -------------------------------------------------

def main(userInput):
    global current_mode, user_tasks  # We keep globals here

    # List Mode
    if current_mode == "list" or current_mode == "edit":
        # Catch 3 Things the Function Returns
        response, current_mode, user_tasks = handle_ChoresList(userInput, current_mode, user_tasks)
        return response

    userInput_clean = userInput.strip().lower()

    # Exit
    if any(word in userInput_clean for word in quitKeyWords):
        return "Good Work Today! Thank you for using Toodle-Doo!"

    # To-Do List
    if any(word in userInput_clean for word in listKeyWords):
        response, current_mode, user_tasks = handle_ChoresList(userInput, current_mode, user_tasks)
        return response

    # Ask for Help
    elif any(word in userInput_clean for word in helpKeyWords):
        return random.choice(sadResponse)

    # Motivation (including yes/no for the quote)
    elif any(word in userInput_clean for word in motiveKeyWords + ["1", "2", "3", "yes", "no"]):
        return handle_Motivation(userInput)

    # Advice
    elif any(word in userInput_clean for word in adviceKeyWords):
        return handle_GiveAdvice(userInput)

    # Saying Thank You
    elif any(word in userInput_clean for word in thankKeyWords):
        return "You're welcome! Hope I could be of assistance :)"

    else:
        return "I'm not sure what to say to that. Please enter something else."

# This should be at the very bottom of your script
if __name__ == "__main__":
    root.mainloop()