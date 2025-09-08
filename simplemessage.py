from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
load_dotenv()

model= ChatOpenAI(model="gpt-4o-mini",temperature=0.7)
message = [
    SystemMessage(content="Translate the following from English to Turkish"),
    HumanMessage(content="Hi! I'm twenty years old. "),
]

if __name__ == "__main__":
    response = model.invoke(message)
    print(response)