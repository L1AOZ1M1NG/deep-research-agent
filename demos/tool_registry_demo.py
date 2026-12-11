from pydantic import BaseModel,Field
from tools.registry import ToolRegistry
from tools.calculator import calc_python_expr
# 1. 定义参数模型
class CalcPythonExprArgs(BaseModel):
    expression:str=Field(
        description="这是一个表达式"
    )

# 2. 创建注册表
registry=ToolRegistry()

# 3. 注册计算器
registry.registry_function(
    name="calc_python_expr",
    description="执行受限的数学表达式计算",
    args_model=CalcPythonExprArgs,
    func=calc_python_expr
)

# 4. 查看 Schema
print(registry.to_openai_tools())

# 5. 执行工具
result = registry.execute_tool(
    "calc_python_expr",
    {"expression": "sqrt(16 + 9) + 2 * 3"}
)


print("计算结果：", result)
