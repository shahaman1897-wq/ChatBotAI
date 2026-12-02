from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage

load_dotenv()

llm= ChatGroq(
    model_name='openai/gpt-oss-120b',
    temperature=0.6
)

message=[
    SystemMessage(content="You are an AI Assistant")
]


while True:
    user=input("Ask Your Query: ")
    if user.lower() in ['exit','quit']:
       break

    message.append(HumanMessage(content=user))


    response= llm.invoke(message)
    message.append(AIMessage(content=response.content))

    print(response.content)

    
