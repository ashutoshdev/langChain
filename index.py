import os
os.environ['GOOGLE_API_KEY'] = ""


from langchain_google_genai import ChatGoogleGenerativeAI
chat = ChatGoogleGenerativeAI(model="gemini-3.5-flash", temperature=0.0)



messages = [
    (
        "system",
        "You are a helpful AI that helps the user make travel plans. Respond only in a single line.",
    ),
    ("human", "I want to go skiing. Which city should I go to?"),
]
first_msg = chat.invoke(messages)
print(first_msg)