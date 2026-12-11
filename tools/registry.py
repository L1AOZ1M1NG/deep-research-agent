from pydantic import BaseModel, Field 

class ToolRegistry:
    def __init__(self):
        self._tools={}

    def registry_function(
        self,
        name:str,
        description:str,
        args_model:type[BaseModel],
        func
    ):
        """注册一个带有 Pydantic 参数模型的工具"""
        if name in self._tools:
            raise ValueError(f"工具已经注册: {name}")

        if not issubclass(args_model,BaseModel):
            raise TypeError("args_model 必须是 Pydantic BaseModel 子类")
        
        if not callable(func):
            raise TypeError("func 必须是可调用对象")
        
        self._tools[name]={
            "description":description,
            "args_model":args_model,
            "func":func,
        }

    def get_tool(self,name:str):
        """根据名称获取工具"""

        if name not in self._tools:
            raise ValueError(f"工具不存在: {name}")

        return self._tools[name]
    
    def to_openai_tools(self):

        tools=[]

        for name,tool in self._tools.items():
            tools.append({
                "type":"function",
                "function":{
                    "name":name,
                    "description":tool["description"],
                    "parameters":tool["args_model"].model_json_schema()
                }
            })
        return tools 
    
    def execute_tool(self,name:str,arguments:dict):
        """验证参数并执行对应工具"""

        tool = self.get_tool(name)

        # 1. Pydantic 验证参数
        args = tool["args_model"].model_validate(arguments)

        # 2. 转换成字典
        validated_args =args.model_dump()

        # 3. 执行 Python 函数
        return tool["func"](**validated_args)
    


