from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage

load_dotenv()

llm= ChatGroq(
    model_name='openai/gpt-oss-120b',
    temperature=0.6
)
mode=int(input('''Choose your AI ..............\n
press 1 for Helpful Assistant \n
press 2 for Sad AI \n
press 3 for Funny AI \n
press 4 for Angry AI \n'''))
if mode==1:
    message=[SystemMessage(content="You are a helpful Assistant that clearly solve problems")]

elif mode==2:
    message=[SystemMessage(content="You are Sad AI that answers in a sad tone")]

elif mode==3:
    message=[SystemMessage(content="You are a Funny AI that frequently jokes around and answer the questions")]
    
else:
    message=[SystemMessage(content="You are a Angry AI that answers in Angry mannner")]
while True:
    user=input("Ask Your Query: ")
    if user.lower() in ['exit','quit']:
       break

    message.append(HumanMessage(content=user))


    response= llm.invoke(message)
    message.append(AIMessage(content=response.content))

    print(response.content)