from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini")

# prompt -> Question template 
prompt1 = ChatPromptTemplate.from_template("Write 2 lines about this topic {topic}")

# output parser -> {clening, only text extract}
parser = StrOutputParser()

# chain -> flow (pipeline)
chain = prompt1 | llm | parser

# Run the chain
result = chain.invoke({"topic":"samosa"})
print(result)