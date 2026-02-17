import datetime
import time

#day & time

name = input("Hi, Enter your name: ")
presentHr = datetime.datetime.now().hour

if 5 <= presentHr <= 11:
    print("Good Morning, ", name)
elif 11 <= presentHr <= 18:
    print("Good Afternoon, ", name)
elif 18 <= presentHr <= 20:
    print("Good Evening, ", name)
else:
    print("Good Night, ", name)



print("Hello, Welcom to Your ChatBot")
print("Please ask me basics Question, for exit Type 'bye'")


#ChatBot memory creation 

chatbot_memory = {
    "hi": "Hello! How can I help you today?",
    "hello": "Hi there! What would you like to talk about?",
    "how are you": "I'm just code, but I'm running perfectly!",
    "what is your name": "I'm your AI chatbot assistant.",
    "who created you": "I was created by a Python developer.",
    "what can you do": "I can answer questions and have simple conversations.",
    "bye": "Goodbye! Have a great day.",
    "thank you": "You're welcome! 😊",
    "what is python": "Python is a popular programming language used for AI and web development.",
    "what is ai": "AI stands for Artificial Intelligence, machines that mimic human thinking.",
    "what is machine learning": "Machine learning allows systems to learn from data.",
    "tell me a joke": "Why do programmers prefer dark mode? Because light attracts bugs!",
    "what is your purpose": "My purpose is to assist and provide useful responses.",
    "what time is it": "I can't check real-time, but you can look at your device clock.",
    "what is your favorite language": "I like Python because it's simple and powerful.",
    "can you help me": "Of course! Tell me what you need help with.",
    "where are you from": "I live inside your computer as code.",
    "what is data science": "Data science is extracting insights from data using algorithms.",
    "what is deep learning": "Deep learning is a subset of machine learning using neural networks.",
    "good morning": "Good morning! Hope you have a productive day!"
}



#Function for reponse

def getRespone(userQuestion):
    userQuestion = userQuestion.lower()
    for eachkey in chatbot_memory:
        if eachkey in userQuestion:
            return chatbot_memory[eachkey]
    return "I'm not able to tell that.."


#userinput

while True:
    userInput = input("Please ask your question: ")
    reply = getRespone(userInput)
    print("Bot response: ", reply)

    if "bye" in userInput.lower():
        break