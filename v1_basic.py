
from openai import OpenAI
client = OpenAI(api_key="your api_key",
base_url="https://api.deepseek.com")
print("input exit break")
while True:
    q = input("you: ")
    if q == "exit":break
    messages = [{"role":"user","content": q}]
    r = client.chat.completions.create(model="deepseek-chat",messages=messages)
    print("AI:",r.choices[0].message.content)
