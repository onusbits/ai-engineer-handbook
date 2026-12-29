"""Code tool: safe calculator. Model-oda code-a eval()/exec() PANNAADHU; numbers + operators mattum.

Nijamaana code-run venumna sandbox (Docker) venum; adhu security stage-la.
"""
import ast
import operator

OPS = {
    ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
    ast.Div: operator.truediv, ast.Pow: operator.pow, ast.USub: operator.neg,
}


def _eval(node):
    # AST-la numbers, + - * / ** mattum allowed; mathadhu ellaam reject
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in OPS:
        left, right = _eval(node.left), _eval(node.right)
        if isinstance(node.op, ast.Pow) and abs(right) > 10:      # periya power = system-a nirukkum
            raise ValueError("power too large")
        return OPS[type(node.op)](left, right)
    if isinstance(node, ast.UnaryOp) and type(node.op) in OPS:
        return OPS[type(node.op)](_eval(node.operand))
    raise ValueError("only numbers and + - * / ** are allowed")


def calculate(expression):
    result = _eval(ast.parse(expression, mode="eval").body)
    return {"expression": expression, "result": round(result, 2)}


DECLARATIONS = [{
    "type": "function",
    "name": "calculate",
    "description": "Calculate a math expression with numbers and + - * / ** and brackets, for example 3 * 6500 * 1.18.",
    "parameters": {
        "type": "object",
        "properties": {"expression": {"type": "string", "description": "Math expression only, no words"}},
        "required": ["expression"],
    },
}]

FUNCTIONS = {"calculate": calculate}
