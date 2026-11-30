class AIChatbot:
  def __init__(self,api_key):
    self.client=OpenAI(api_key=api_key,base_url="https://api.deepseek.com")
  def chat(self,text):
    try:
      messages=[{"role"="user","content"=text}]
      r=self.client.chat.completions.create(model="deepseek-reasoner",messages=messages)
      return r.choices[0].message.content
    except Exception as e:
      return f"Something went wrong：{e}"
  bot=AIChatbot(os.getenv("DEEPSEEK_API_KEY"))
  print(bot.chat("hello")
