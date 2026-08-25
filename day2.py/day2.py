import tkinter as tk
from tkinter import scrolledtext
from google import genai
from google.genai import types
from dotenv import load_dotenv
import os
import json

# -------------------------------------------------
# GEMINI API SETUP
# -------------------------------------------------

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key not found in .env file.")

client = genai.Client(api_key=API_KEY)


# -------------------------------------------------
# MEMORY FILE
# -------------------------------------------------

MEMORY_FILE = "chat_memory.json"


# -------------------------------------------------
# LOAD MEMORY
# -------------------------------------------------

def load_memory():

    if os.path.exists(MEMORY_FILE):

        try:
            with open(MEMORY_FILE, "r", encoding="utf-8") as file:
                return json.load(file)

        except Exception:
            return []

    return []


# -------------------------------------------------
# SAVE MEMORY
# -------------------------------------------------

def save_memory():

    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(
            conversation_memory,
            file,
            indent=4,
            ensure_ascii=False
        )


# -------------------------------------------------
# CONVERSATION MEMORY
# -------------------------------------------------

conversation_memory = load_memory()


# -------------------------------------------------
# GET GEMINI RESPONSE
# -------------------------------------------------

def get_response():

    question = input_box.get("1.0", tk.END).strip()

    if question == "":
        return

    # Display user's question
    chat_box.insert(
        tk.END,
        "You: " + question + "\n\n",
        "user"
    )

    # Clear input box
    input_box.delete("1.0", tk.END)

    # Show searching message
    chat_box.insert(
        tk.END,
        "Bot: Searching for current information...\n\n",
        "bot"
    )

    chat_box.see(tk.END)

    try:

        # -------------------------------------------------
        # CREATE CONVERSATION HISTORY
        # -------------------------------------------------

        conversation_text = ""

        for message in conversation_memory:

            conversation_text += (
                "User: "
                + message["user"]
                + "\n"
            )

            conversation_text += (
                "Bot: "
                + message["bot"]
                + "\n\n"
            )


        # -------------------------------------------------
        # PROMPT
        # -------------------------------------------------

        prompt = f"""
You are a helpful AI chatbot with access to Google Search.

Remember relevant information from the previous conversation.

Previous conversation:
{conversation_text}

Current user question:
{question}

IMPORTANT INSTRUCTIONS:

1. If the user asks for current news, latest news,
   today's news, recent updates, breaking news,
   current events, or latest information,
   USE GOOGLE SEARCH.

2. Search the web for recent and reliable information.

3. Give the user a short and clear summary.

4. Mention the date of the news when appropriate.

5. Do not make up current news.

6. If the user asks about India, search specifically
   for recent Indian news.

7. If the user asks about technology, AI, sports,
   business, politics, entertainment, or another topic,
   search specifically for recent information about it.

8. For normal questions that do not require current
   information, answer normally.

Answer naturally and clearly.
"""


        # -------------------------------------------------
        # GOOGLE SEARCH TOOL
        # -------------------------------------------------

                # -------------------------------------------------
        # ASK GEMINI
        # -------------------------------------------------

        response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents=prompt,
    config=types.GenerateContentConfig(
        tools=[
            types.Tool(
                google_search=types.GoogleSearch()
            )
        ]
    )
)

        answer = response.text


        # -------------------------------------------------
        # SAVE MEMORY
        # -------------------------------------------------

        conversation_memory.append({
            "user": question,
            "bot": answer
        })

        save_memory()


        # -------------------------------------------------
        # REMOVE SEARCHING MESSAGE
        # -------------------------------------------------

        chat_box.delete(
            "end-3l linestart",
            "end-1l"
        )


        # -------------------------------------------------
        # DISPLAY ANSWER
        # -------------------------------------------------

        chat_box.insert(
            tk.END,
            "Bot: " + answer + "\n\n",
            "bot"
        )

    except Exception as e:

        chat_box.delete(
            "end-3l linestart",
            "end-1l"
        )

        chat_box.insert(
            tk.END,
            "Bot: Sorry, I couldn't get the information.\n\n",
            "bot"
        )

        chat_box.insert(
            tk.END,
            "Error: " + str(e) + "\n\n",
            "bot"
        )

    chat_box.see(tk.END)


# -------------------------------------------------
# CLEAR CHAT AND MEMORY
# -------------------------------------------------

def clear_chat():

    global conversation_memory

    chat_box.delete(
        "1.0",
        tk.END
    )

    conversation_memory = []

    save_memory()


# -------------------------------------------------
# SHOW PREVIOUS CHAT
# -------------------------------------------------

def display_memory():

    for message in conversation_memory:

        chat_box.insert(
            tk.END,
            "You: " + message["user"] + "\n\n",
            "user"
        )

        chat_box.insert(
            tk.END,
            "Bot: " + message["bot"] + "\n\n",
            "bot"
        )


# -------------------------------------------------
# MAIN WINDOW
# -------------------------------------------------

window = tk.Tk()

window.title("My Gemini AI News Chatbot")
window.geometry("700x700")
window.configure(bg="#f5f5f5")


# -------------------------------------------------
# HEADING
# -------------------------------------------------

title = tk.Label(
    window,
    text="🤖 deekshitha GPT",
    font=("Arial", 24, "bold"),
    bg="#f5f5f5"
)

title.pack(pady=15)


# -------------------------------------------------
# CHAT DISPLAY
# -------------------------------------------------

chat_box = scrolledtext.ScrolledText(
    window,
    width=75,
    height=25,
    font=("Arial", 12),
    wrap=tk.WORD
)

chat_box.pack(
    padx=20,
    pady=10
)


# -------------------------------------------------
# TEXT FORMATTING
# -------------------------------------------------

chat_box.tag_config(
    "user",
    justify="right"
)

chat_box.tag_config(
    "bot",
    justify="left"
)


# -------------------------------------------------
# INPUT LABEL
# -------------------------------------------------

input_label = tk.Label(
    window,
    text="Ask for news or any question:",
    font=("Arial", 13, "bold"),
    bg="#f5f5f5"
)

input_label.pack(
    anchor="w",
    padx=25
)


# -------------------------------------------------
# INPUT BOX
# -------------------------------------------------

input_box = tk.Text(
    window,
    width=65,
    height=3,
    font=("Arial", 12)
)

input_box.pack(
    padx=20,
    pady=8
)


# -------------------------------------------------
# BUTTON FRAME
# -------------------------------------------------

button_frame = tk.Frame(
    window,
    bg="#f5f5f5"
)

button_frame.pack(pady=10)


# -------------------------------------------------
# SUBMIT BUTTON
# -------------------------------------------------

submit_button = tk.Button(
    button_frame,
    text="Submit",
    font=("Arial", 12, "bold"),
    width=12,
    command=get_response
)

submit_button.pack(
    side=tk.LEFT,
    padx=10
)


# -------------------------------------------------
# CLEAR BUTTON
# -------------------------------------------------

clear_button = tk.Button(
    button_frame,
    text="Clear",
    font=("Arial", 12),
    width=12,
    command=clear_chat
)

clear_button.pack(
    side=tk.LEFT,
    padx=10
)


# -------------------------------------------------
# DISPLAY OLD MEMORY
# -------------------------------------------------

display_memory()


# -------------------------------------------------
# START APPLICATION
# -------------------------------------------------

window.mainloop()