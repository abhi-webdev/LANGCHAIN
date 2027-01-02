from langchain_core.runnables import RunnableLambda, RunnableSequence, RunnableParallel, RunnableBranch
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv


# Remember: Sequence = One after another
multiply = RunnableLambda(lambda x: x * 2)
add = RunnableLambda(lambda x: x+3)

# chain = multiply | add
chain = RunnableSequence(multiply, add)

print(chain.invoke(5))



# Runnable parallel -> Execute multiple input with together

chain1 = RunnableParallel(
    multiply = RunnableLambda(lambda x: x ** 2),
    cube=RunnableLambda(lambda x: x ** 3),
    double=RunnableLambda(lambda x: x * 2)
)

print(f"Runnable parallel {chain1.invoke(2)} ")


# Runnable Branch -> If-else condition

chain2 = RunnableBranch(
    (
        lambda x : x > 0,
        RunnableLambda(lambda x : "positive")
    ), 
    (
        lambda x: x < 0,
        RunnableLambda(lambda x: "Negative")
    ),
    RunnableLambda(lambda x : 'Zero')
)


print(chain2.invoke(0))

