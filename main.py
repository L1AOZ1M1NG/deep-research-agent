import os 
from dotenv import  load_dotenv
from openai import OpenAI 

load_dotenv(override=True) 

api_key = os.getenv("DEEPSEEK_API_KEY")

if not api_key:
    raise RuntimeError("DEEPSEEK_API_KEY未配置")

client=OpenAI(
    api_key=api_key,
    base_url="https://api.deepseek.com"
)

messages=[
        {
            "role":"system",
            "content":"你是一个笑话大师"
        }
    ]

while True:
    user_input=input("User:")
    if user_input== "exit":
        break
    
    messages.append({"role":"user","content":user_input})


    stream = client.chat.completions.create(
        model="deepseek-flash",
        messages=messages,
        extra_body={"thinking":{"type":"disabled"}},
        max_tokens=512,
        stream=True
    )

    full_response=""

    print("Assistant: ", end="", flush=True)

    for chunk in stream:
        # print(chunk.model_dump_json(indent=2))


        if not chunk.choices:
            continue

        content=chunk.choices[0].delta.content

        if content:
            print(content,end="",flush=True)
            full_response+=content
    messages.append({"role":"assistant","content":full_response})

print()

