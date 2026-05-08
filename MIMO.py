from openai import OpenAI

client = OpenAI(
    api_key="sk-c4u6saoa5838wryi4s2ilz0ilj9l2mz5w9vp9qw7q8een9dm",
    base_url="https://api.xiaomimimo.com/v1"
)

response = client.chat.completions.create(
    model="mimo-v2-flash",
    messages=[{"role": "user", "content": "你好，MiMo！"}]
)
print(response.choices[0].message.content)