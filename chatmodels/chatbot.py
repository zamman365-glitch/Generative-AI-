
from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

model = init_chat_model(
    "google_genai:gemini-3.5-flash-lite",
    temperature=1.0
)
print("Choose your AI mode")
print("Press 1 for Angry mode")
print("Press 2 for Funny mode")
print("Press 3 for Sad mode")

choice=int(input("tell your response :-"))
if choice==1:
    mode="You are a angry AI agent.You respond very rude and agressively"
elif choice==2:
    mode="You are a funny AI agent. You respond in a humorous way and find jokes in every response"
elif choice==3:
    mode="You are a sad AI agent. You respond in a melancholic way and find sadness in every response"

messages = [
    SystemMessage(content=mode)
]

print("------- Welcome! Type 0 to exit the application -------")

while True:

    prompt = input("You: ")

    if prompt == '0':
        print("BOT: Goodbye!")
        break

    # Store user message
    messages.append(HumanMessage(content=prompt))

    # Generate response
    response = model.invoke(messages)

    # Store AI response
    messages.append(AIMessage(content=response.content))

    # Display response
    content = response.content

    if isinstance(content, list):
        for block in content:
            if block.get("type") == "text":
                print("BOT:", block["text"])
    else:
        print("BOT:", content)
