from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model="gpt-6-luna")

message = [
    SystemMessage(content="you are the helpful assistance"),
    HumanMessage(content="Tell me about langchain")
]

result = model.invoke(message)

AIMessage = result.content

message.append(AIMessage)

print(message)