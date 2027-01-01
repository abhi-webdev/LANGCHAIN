from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna")

# prompt template 1
template1 = PromptTemplate(
    template="Write a detailed report of {topic}",
    input_variables=['topic']
)

# prompt template 2
template2 = PromptTemplate(
    template="Write a 5 line summary of {text}",
    input_variables=['text']
)

prompt1 = template1.invoke({'topic':'black hole'})

result = llm.invoke(prompt1)

prompt2 = template2.invoke({'text':result.content})

result1 = llm.invoke(prompt2)

print(result1.content)