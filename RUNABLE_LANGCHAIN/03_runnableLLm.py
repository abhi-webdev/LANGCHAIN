from langchain_openai import OpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

# prompt template
prompt = PromptTemplate.from_template("Explain {topic} in simple words.")

# model 
model = OpenAI(model="")

# parser 
parser = StrOutputParser()

# connect all into the chain 

chain = prompt | model | parser

print(chain.invoke({"topic" : "python"}))