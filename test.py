import os
from openai import OpenAI
my_key=os.getenv("DEEPSEEK_API_KEY")
client = OpenAI(api_key=my_key,base_url = "https://api.deepseek.com")
print("这是一个只能聊三句的程序")
count=0
while True:
    q = input("你：")
    if q =="exit":
        break
    count +=1
    if count>3:
        print("对话次数用尽")
        break
    messages = [{"role":"user","content":q}]
        try:
            r = client.chat.completions.create(
                model="deepseek-reasoner",
                messages=messages
            )
            print("AI":,r.choices[0].message.content)
        except Exception as e:
            print(f"[网络请求出错了]:{e}")
            print("请检查网络连接或API余额")
