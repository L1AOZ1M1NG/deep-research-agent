#JSON SCHEMA 是对模型返回的调用函数的参数的软性限制
#就是写在tools的"parameters":json_scheme

#pydantic通过python类的定义来对数据结构作约束

from pydantic import BaseModel,Field 

class SearchArgs(BaseModel):
    query: str=Field(
        description="搜索关键词",
        min_length=1,
        max_length=100
    )
    
    max_result: int=Field(
        description="最大搜索结果数量",
        ge=1,
        le=10,
        default=5   
    )

print(SearchArgs.model_json_schema())