import os
import dotenv
from openai import OpenAI
dotenv.load_dotenv()
TENCENT_API_KEY = os.getenv("TENCENT_API_KEY")

client = OpenAI(
    base_url="https://tokenhub.tencentmaas.com/v1",
    api_key=TENCENT_API_KEY
)

response = client.chat.completions.create(
    model="deepseek-v4-pro",
    messages=[
        {
            "role":"user",
            "content": "你好，请你介绍一下你自己！"
        }
    ]
)

print(response.choices[0].message.content)