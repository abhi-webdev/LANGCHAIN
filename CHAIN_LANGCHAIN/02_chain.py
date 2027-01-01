from langchain_core.output_parsers  import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model="gpt-6-luna")
parser = StrOutputParser()

prompt1 = ChatPromptTemplate.from_template("Ek {cuisine} restaurant ke liye 1 cool naam batao.")

chain1 = prompt1 | model | parser

prompt2 = ChatPromptTemplate.from_template("Is restaurant naam ke liye 1 funny tagline likho: {restaurant_name}")

chain2 = {"restaurant_name": prompt1}| prompt2 | model | parser

result = chain2.invoke({"cuisine": "Hindi"})

print(result)

