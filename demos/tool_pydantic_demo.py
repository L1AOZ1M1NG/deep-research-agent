import os 
from dotenv import load_dotenv
from openai import OpenAI 
from pydantic import BaseModel,Field,ValidationError
import json


load_dotenv(override=True)

api_key = os.getenv("DEEPSEEK_API_KEY")

if not api_key:
    raise RuntimeError("没有配置api")

base_url="https://api.deepseek.com"

model="deepseek-flash"

client=OpenAI(api_key=api_key,base_url=base_url)

def multiply(a:int,b:int):
    return a*b 

TOOL_REGISTRY={
    "multiply":multiply
}




class MultiplyArgs(BaseModel):
    a:int=Field(
        description="第一个参数"
    )
    b:int=Field(
        description="第二个参数"
    )

tools=[
    {
        "type":"function",
        "function":{
            "name":"multiply",
            "description":"两个数乘法计算",
            "parameters":MultiplyArgs.model_json_schema()
        }
    }
]


messages=[{
    "role":"system",
    "content":"你暂时是个计算机,要是使用计算工具计算"
},
    {
    "role":"user",
    "content":"计算123乘456"
    }
]

response=client.chat.completions.create(
    messages=messages,
    model=model,
    tools=tools,
    tool_choice="auto",
    #extra_body={"thinking": {"type": "disabled"}},
    stream=False,
    extra_body={"thinking": {"type": "disabled"}}
)

message=response.choices[0].message

if not message.tool_calls:
    print(message.content)
    SystemExit(0)

messages.append(message)

for tool_call in message.tool_calls:
    name = tool_call.function.name
    if name not in TOOL_REGISTRY:
        raise ValueError(f"未知tool:{name}")
    arguments=json.loads(tool_call.function.arguments)
    try:
        args=MultiplyArgs(**arguments)
    except ValidationError as e:
        print("参数验证失败：")
        print(e)
        raise SystemExit(1)
    
    func=TOOL_REGISTRY[name]
    result = func(a=args.a,b=args.b)
    print("验证通过")
    print("计算结果:", result)

    messages.append({
        "role":"tool",
        "tool_call_id":tool_call.id,
        "content":str(result)
    })

response=client.chat.completions.create(
    model=model,
    tool_choice="none",
    tools=tools,
    messages=messages,
    #extra_body={"thinking": {"type": "disabled"}},
    stream=False,
    extra_body={"thinking": {"type": "disabled"}}

)

print(response.choices[0].message.content)