# {
#   "content": "",
#   "refusal": null,
#   "role": "assistant",
#   "annotations": null,
#   "audio": null,
#   "function_call": null,
#   "tool_calls": [
#     {
#       "id": "call_00_DTepDQ5OT29G19YX3xHg5135",
#       "function": {
#         "arguments": "{\"a\": 123, \"b\": 456}",
#         "name": "multiply"
#       },
#       "type": "function",
#       "index": 0
#     }
#返回结果belike  response.choices[0].message
#这里content是空因为，agent想调用函数啊


import os 
from dotenv import load_dotenv 
from openai import OpenAI
import json

load_dotenv(override=True)

api_key=os.getenv("DEEPSEEK_API_KEY")

if not api_key:
    raise RuntimeError("未配置模型API")

client=OpenAI(api_key=api_key,base_url="https://api.deepseek.com")

model="deepseek-flash"

messages = [
    {
        "role": "system",
        "content": "你是一名助手，计算乘积时必须使用工具。"
    },
    {
        "role": "user",
        "content": "计算123乘以456。"
    }
]

def multiply(a:int,b:int):
    return a*b 

#供python程序调用的 管理有哪些工具、如何找到工具
TOOL_REGISTRY={
    "multiply":multiply
    }



#tools是提供给LLM的说明书
#里面的内容parameters可以通过jsonschema来写
tools = [
    {
        "type": "function",
        "function": {
            "name": "multiply",
            "description": "计算两个整数的乘积",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {
                        "type": "integer",
                        "description": "第一个整数"
                    },
                    "b": {
                        "type": "integer",
                        "description": "第二个整数"
                    }
                },
                "required": ["a", "b"]
            }
        }
    }
]


response=client.chat.completions.create(
    model=model,
    stream=False,
    messages=messages,
    #LLM自行调用啊
    tool_choice="auto",
    #给LLM的说明书
    tools=tools,
    extra_body={"thinking": {"type": "disabled"}}
)

message=response.choices[0].message

print(message.model_dump_json(indent=2))


if not message.tool_calls:
    print(message.content)
    raise SystemExit(0)

messages.append(message)


#ToolExecutor	管理如何执行工具
#这里调用tool的部分可以被封装为函数
for tool_call in message.tool_calls:
    name = tool_call.function.name
    #把str转化为字典
    arguments=json.loads(tool_call.function.arguments)

    if name not in TOOL_REGISTRY:
        raise ValueError(f"未知工具:{name}")
    
    func=TOOL_REGISTRY[name]
    #把字典解包为变量 a=1，b=2
    result=func(**arguments)

    print("工具名称:", name)
    print("工具参数:", arguments)
    print("执行结果:", result)
    #记录调用id以及对应结果
    messages.append({"role":"tool","tool_call_id":tool_call.id,"content":str(result)})



#再次调用LLM
response = client.chat.completions.create(
    model="deepseek-flash",
    messages=messages,
    tools=tools,
    #第二次禁止调用
    tool_choice="none",
    extra_body={"thinking": {"type": "disabled"}},
    stream=False
)

print(
    "Assistant:",
    response.choices[0].message.content
)