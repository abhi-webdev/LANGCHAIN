from langchain_core.runnables import RunnableParallel
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model="gpt-6-luna")
parser = StrOutputParser()

prompt_summary = ChatPromptTemplate("{topic}") 
prompt_quiz = ChatPromptTemplate(prompt_summary) 

summary_chain = prompt_summary | model | parser
quiz_chain = prompt_quiz | model | parser

paralle_Chain = RunnableParallel(
    summary = summary_chain,
    quiz = quiz_chain
)

result = paralle_Chain.invoke({"topic" : "Python"})

print(result['summary'])
print(result['quiz'])

