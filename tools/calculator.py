# Expression(
#     body=BinOp(
#         left=Constant(value=2),
#         op=Add(),
#         right=BinOp(
#             left=Constant(value=3),
#             op=Mult(),
#             right=Constant(value=4))))



# Call(
#     func=Name(id='sqrt', ctx=Load()),
#     args=[
#         Constant(value=16)
#     ],#位置参数
#     keywords=[]#关键词参数
# )

# Call
# ├── func: Name(id='sqrt')
# └── args:
#     └── BinOp
#         ├── left: Constant(16)
#         ├── op: Add
#         └── right: Constant(9)


# Name(
#     id='pi',
#     ctx=Load()
# )


#ast.prase(expression)
#得到Expression
#Expression.body就是我们要的结果
#ast得到的expression.body有三种结果Call,BinOp,Name





import ast 
import operator 
import math

operators={
    ast.Add:operator.add,
    ast.Sub:operator.sub,
    ast.Mult:operator.mul,
    ast.Div:operator.truediv,
}

functions={
    "sqrt": math.sqrt,
    "pi":math.pi,
}




def _eval_node(node):

    # 处理数字常量
    if isinstance(node,ast.Constant):
        if type(node.value) not in (int,float):
            raise ValueError("只允许数字")
        
        return node.value 
    
    # 处理二元运算
    elif isinstance(node,ast.BinOp):

        left=_eval_node(node.left)
        right=_eval_node(node.right)

        op = operators.get(type(node.op))

        if op is None:
            raise ValueError("不支持的运算符")
        
        return op(left,right)
    
    elif isinstance(node,ast.Call):
        if not isinstance(node.func, ast.Name):
            raise ValueError("不允许调用该函数")

        if node.func.id not in functions:
            raise ValueError("没有这个函数")
        
        func = functions[node.func.id]

        if not callable(func):
            raise ValueError("改名称函数不可调用")

        if node.keywords:
            raise ValueError("不支持关键词参数")

        
        #应对sqrt(2+3)的情况因此参数要调用_eval_node解析
        args=[_eval_node(arg) for arg in node.args]

        
        if len(node.args) !=1:
            raise ValueError(" Sqrt 只接受一个参数")

        return func(*args) #按位置参数，**按关键词参数适合字典
    
    elif isinstance(node,ast.Name):
        if node.id not in functions:
            raise ValueError("不允许使用改名称")
        
        value = functions[node.id]

        if callable(value):
            raise ValueError("不能直接使用函数名称")
        
        return value
    
    else:
        raise ValueError("不支持的表达式")
    

def calc_python_expr(expression):

    tree = ast.parse(expression,mode="eval")

    return _eval_node(tree.body)


# test_cases = [
#     "sqrt(16)",
#     "pi",
#     "sqrt(16 + 9)",
#     "sqrt(16, 25)",
#     "sqrt(x=16)",
#     "unknown(16)",
#     "pi()",
# ]

# for expression in test_cases:
#     try:
#         result = my_calculate(expression)
#         print(expression, "=", result)

#     except Exception as e:
#         print(expression, "执行失败:", e)

