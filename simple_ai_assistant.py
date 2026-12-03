from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client= OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)
messages=[]

messages.append({
    "role": "system",
    "content": "Act like a humorous and witty assistant. You are a helpful AI assistant that responds to user queries in a funny and clever manner and always under 20 words."
})

while True:
    user_input = input("\nSoumik: ")

    if user_input.lower() in ["exit","quit","bye"]:
        print("Exiting the chat...")
        break

    messages.append({
        "role": "user",
        "content": user_input
    })

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=messages
    ) 

    messages.append({
        "role": "assistant",
        "content": response.choices[0].message.content
    })

    print("LLM RESPONSE : " + response.choices[0].message.content) #Response from LLM

