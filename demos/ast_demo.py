#LLM负责理解计算需求
#Python程序负责确定性计算
#ast负责约束着计算
#各司其职

import ast

expressions = [
    "2 + 3",
    "2 + 3 * 4",
    "sqrt(16)",
    "10 / 2"
]

for expression in expressions:
    tree = ast.parse(expression, mode="eval")
    print(tree.body)
    print(f"\n表达式: {expression}")
    print(ast.dump(tree, indent=4))