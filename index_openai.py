import os
os.environ['OPENAI_API_KEY'] = ""

from langchain_openai import ChatOpenAI
# from langchain.schema import HumanMessage, SystemMessage, AIMessage


chat = ChatOpenAI()
messages = [
    (
        "system",
        "You are a helpful AI that helps the user make travel plans. Respond only in a single line.",
    ),
    ("human", "I want to go skiing. Which city should I go to?"),
]
first_msg = chat.invoke(messages)
# first_msg


print(first_msg.content)

print(first_msg.usage_metadata["total_tokens"])