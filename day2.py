import tkinter as tk
from tkinter import scrolledtext
from google import genai

# -------------------------------------------------
# GEMINI API SETUP
# -------------------------------------------------

# Replace this with your Gemini API key
API_KEY = ""

client = genai.Client(api_key="")


# -------------------------------------------------
# FUNCTION TO GET GEMINI RESPONSE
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

    # Show waiting message
    chat_box.insert(
        tk.END,
        "Bot: Thinking...\n\n",
        "bot"
    )

    chat_box.see(tk.END)

    # Ask Gemini
    try:

        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=question
        )

        answer = response.text

        # Remove "Thinking..."
        chat_box.delete(
            "end-3l linestart",
            "end-1l"
        )

        # Display Gemini answer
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
            "Bot: Sorry, I couldn't connect to Gemini.\n",
            "bot"
        )

        chat_box.insert(
            tk.END,
            "Error: " + str(e) + "\n\n",
            "bot"
        )

    chat_box.see(tk.END)


# -------------------------------------------------
# CLEAR CHAT
# -------------------------------------------------

def clear_chat():

    chat_box.delete("1.0", tk.END)


# -------------------------------------------------
# MAIN WINDOW
# -------------------------------------------------

window = tk.Tk()

window.title("My Gemini AI Chatbot")
window.geometry("700x700")
window.configure(bg="#f5f5f5")


# -------------------------------------------------
# HEADING
# -------------------------------------------------

title = tk.Label(
    window,
    text="🤖 My Gemini AI Chatbot",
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


# Text formatting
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
    text="Ask your question:",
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
# START APPLICATION
# -------------------------------------------------

window.mainloop()