from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model='gpt-6-luna', temperature=0, max_completion_tokens=10)  # less temperature will give accurate result (temperature range = (0 to 2))  # max_completion_token decide how many words do you want to take

result = llm.invoke("what is the capital of india?")
print(result.content)