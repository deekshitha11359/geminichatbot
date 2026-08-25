print("hello! Iam your first program.")

name="Alex"
print("hello," + name)

name=input("what is your name?")
print("nice to meet you," +name)

name=input("what is your name?")
colour=input("what is favourite colour?")
print("Hi" + name + ","+colour +" is a lovely colour!")

mood=input("how are you?")
if mood== "good":
    print("great to hear!")
else:
    print("i hope your day gets better!")

mood=input("how are you!")
if mood== "good":
    print("great to hear!")
elif mood == "bad":
    print("sorry to hear that.iam here to chat")
elif mood == "tired":
    print("get some rest soon!")
else:
    print("thank you for sharing")

while True:
    message=input("You:")
    print("bot: I heard you say" + message)

while True:
    message=input("You: ")
    if message == "Bye":
        print("bot:Goodbye!")
        break
    print("bot: I Heard you say" + message)

print("Hi! i am a chatbot.what is your name?")
name=input("you:")
print("nice to meet you,"+ name + "! type bye to leave.")

while True:
    message = input(name + ":")
    if message == "bye":
        print("chatbot: goodbye, " + name + "!")
        break
    elif message == "hello":
        print("chatbot:hello there !")
    elif message == "how are you":
        print("chatbot: I am just code, but I feel great!")
    else:
        print("chatbot: I am not sure how to answer that yet.")

message = " oh hello there friend"
if "hello" in message:
    print("Found a greeting!")

message = input("you:")
message = message.lower()

import tkinter as tk
window = tk.Tk()
window.title(" My chatbot")
label =tk.Label(window, text ="hello! I am your chatbot.")
label.pack(padx=20, pady=20)
window.mainloop()
