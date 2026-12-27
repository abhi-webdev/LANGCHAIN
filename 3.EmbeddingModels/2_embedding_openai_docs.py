from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = OpenAIEmbeddings(model='text-embedding-3-small', dimensions=32)

document = [
    "Delhi is the capital of india",
    "Where is the capital of Bihar?",
    "What is your name",
    "I belong to Bihar"
]

response = embedding.embed_documents(document)
print(str(response))

