from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model='gpt-6-luna')

result = llm.invoke("what is the capital of india?")

print(result)