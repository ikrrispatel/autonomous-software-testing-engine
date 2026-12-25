import ast
from copy import deepcopy

SWAP = {
    ast.Add: ast.Sub,
    ast.Sub: ast.Add,
    ast.Mult: ast.Add,
    ast.FloorDiv: ast.Mod,
    ast.Mod: ast.FloorDiv,
    ast.GtE: ast.Gt,
    ast.LtE: ast.Lt,
    ast.Lt: ast.LtE,
    ast.Gt: ast.GtE,
    ast.Eq: ast.NotEq,
    ast.NotEq: ast.Eq,
}


def mutants(source):
    tree = ast.parse(source)
    for i, original in enumerate(ast.walk(tree)):
        copy = deepcopy(tree)
        n = list(ast.walk(copy))[i]
        if isinstance(n, ast.If):
            label = "decision"
            n.test = ast.UnaryOp(ast.Not(), n.test)
        elif isinstance(n, ast.BinOp) and type(n.op) in SWAP:
            label = type(n.op).__name__
            n.op = SWAP[type(n.op)]()
        elif isinstance(n, ast.Compare) and len(n.ops) == 1 and type(n.ops[0]) in SWAP:
            label = type(n.ops[0]).__name__
            n.ops[0] = SWAP[type(n.ops[0])]()
        elif isinstance(n, ast.Constant) and type(n.value) is int:
            label = "constant"
            n.value += 1
        elif isinstance(n, ast.Return) and n.value is not None:
            label = "return"
            n.value = ast.Constant(None)
        else:
            continue
        yield f"{label}@{original.lineno}.{i}", ast.unparse(copy)
