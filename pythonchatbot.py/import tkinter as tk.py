import tkinter as tk
from tkinter import scrolledtext

# Function to generate chatbot response
def chatbot_response(question):
    question = question.lower()

    if "hello" in question or "hi" in question:
        return "Hello! How can I help you?"
    elif "ai" in question:
        return "AI stands for Artificial Intelligence. It enables computers to perform tasks that normally require human intelligence."
    elif "python" in question:
        return "Python is a popular programming language used for AI, web development, data science, and automation."
    elif "college" in question:
        return "I can help you with college information, subjects, courses, and other questions."
    elif "how are you" in question:
        return " I'm fine ,how about you?"
    elif "bye" in question:
        return "Goodbye! Have a nice day!"
    else:
        return "Sorry, I don't know the answer to that question yet."


# Submit button function
def submit_question():
    question = question_box.get("1.0", tk.END).strip()

    if question == "":
        chat_area.insert(tk.END, "Please enter a question.\n\n")
        return

    response = chatbot_response(question)

    chat_area.insert(tk.END, "You: " + question + "\n")
    chat_area.insert(tk.END, "Bot: " + response + "\n\n")

    question_box.delete("1.0", tk.END)


# Clear button function
def clear_chat():
    chat_area.delete("1.0", tk.END)


# Create main window
window = tk.Tk()
window.title("Chatbot")
window.geometry("600x650")
window.resizable(False, False)


# Title
title = tk.Label(
    window,
    text=" Chatbot",
    font=("Arial", 24, "bold")
)
title.pack(pady=15)


# Description box
description_label = tk.Label(
    window,
    text="Description",
    font=("Arial", 14, "bold")
)
description_label.pack(anchor="w", padx=30)

description_box = tk.Text(
    window,
    height=4,
    width=65,
    font=("Arial", 11)
)
description_box.pack(padx=30, pady=5)

description_box.insert(
    tk.END,
    "This chatbot allows users to ask questions and receive answers."
)


# Chat area
chat_label = tk.Label(
    window,
    text="Chat",
    font=("Arial", 14, "bold")
)
chat_label.pack(anchor="w", padx=30, pady=(15, 5))

chat_area = scrolledtext.ScrolledText(
    window,
    height=15,
    width=65,
    font=("Arial", 11)
)
chat_area.pack(padx=30)


# Question box
question_label = tk.Label(
    window,
    text="Enter your question:",
    font=("Arial", 14, "bold")
)
question_label.pack(anchor="w", padx=30, pady=(15, 5))

question_box = tk.Text(
    window,
    height=3,
    width=65,
    font=("Arial", 11)
)
question_box.pack(padx=30)


# Submit button
submit_button = tk.Button(
    window,
    text="Submit",
    font=("Arial", 12, "bold"),
    command=submit_question
)
submit_button.pack(pady=10)


# Clear button
clear_button = tk.Button(
    window,
    text="Clear Chat",
    font=("Arial", 11),
    command=clear_chat
)
clear_button.pack()


# Start application
window.mainloop()