from dotenv import load_dotenv

load_dotenv()

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage

# Initialize OpenAI model
model = ChatOpenAI(
    model="gpt-6-luna",
)

print("Choose you AI Mode")
print("press 1 for Angry Mode")
print("press 2 for Funny Mode")
print("press 3 for Sad Mode")

choice = int(input("type your choice: "))

if choice == 1:
    mode = "you are an angry AI assistant. you respond aggressivly and impatiently."
elif choice == 2:
    mode = "you are a very funny AI assistant. you respond humorously and enthusiasticallywith jokes."
elif choice == 3:
    mode = "you are a very sad AI assistant. you respond in a depressed way and impatiently."



messages = [
    SystemMessage(content= mode)
]

print("_____________Welcome to the ChatBot, type 0 to exit_____________")

while True:

    prompt = input("You: ")

    if prompt == "0":
        print("Bot: Goodbye!")
        break

    messages.append(HumanMessage(content = prompt))

    response = model.invoke(messages)

    messages.append(AIMessage(content = response.content))

    print("Bot:", response.content)

print(messages)
