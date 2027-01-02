from langchain_core.runnables import RunnableLambda
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

def square(x) :
    return x * x

runnable = RunnableLambda(square)

# print(runnable.invoke(5))
# print(runnable.batch([2,3,4,5]))


# Methods in runable 
# invoke() -> 	Process one input
# batch()  -> process multiple input
# stream() -> receive output incrementaly
# ainvoke() -> Asynchronously process one input
# abatch() -> Asynchronosuly process multiple input


#  stream 

# model = ChatOpenAI(model="gpt-6-luna")

for chunk in model.stream("Explain python langchain"):
    print(chunk.content, end='', flush=True)





