"""Only used with reviewed source from the fixture registry."""

import ast
from types import CodeType, FunctionType

from .model import analyze


class Inject(ast.NodeTransformer):
    def __init__(self):
        self.decisions = 0

    def visit(self, node):
        if isinstance(node, (ast.If, ast.While, ast.For)):
            key = self.decisions
            self.decisions += 1
            if isinstance(node, ast.For):
                node.iter = ast.Call(
                    ast.Name("_items", ast.Load()), [ast.Constant(key), node.iter], []
                )
            else:
                node.test = ast.Call(
                    ast.Name("_branch", ast.Load()), [ast.Constant(key), node.test], []
                )
        updated = self.generic_visit(node)
        if isinstance(node, ast.stmt) and not isinstance(node, ast.FunctionDef):
            return [
                ast.Expr(
                    ast.Call(
                        ast.Name("_line", ast.Load()),
                        [ast.Constant("L" + str(node.lineno))],
                        [],
                    )
                ),
                updated,
            ]
        return updated


class Probe:
    def __init__(self, source: str):
        self.model = analyze(source)
        self.hits: set[str] = set()

        def branch(k, v):
            flag = bool(v)
            self.hits.add(f"B{k}:{int(flag)}")
            return flag

        def items(k, values):
            for v in values:
                branch(k, True)
                yield v
            branch(k, False)

        env: dict = {
            "__builtins__": {
                "int": int,
                "list": list,
                "bool": bool,
                "str": str,
                "len": len,
                "abs": abs,
                "range": range,
                "ValueError": ValueError,
                "ZeroDivisionError": ZeroDivisionError,
                "sorted": sorted,
                "min": min,
                "max": max,
                "sum": sum,
            },
            "_line": self.hits.add,
            "_branch": branch,
            "_items": items,
        }
        tree = Inject().visit(ast.parse(source))
        module = compile(ast.fix_missing_locations(tree), "<reviewed>", "exec")
        (body,) = [
            c
            for c in module.co_consts
            if isinstance(c, CodeType) and c.co_name == self.model.name
        ]
        self.fn = FunctionType(body, env)
        env[self.model.name] = self.fn

    def __call__(self, args: list):
        self.hits.clear()
        try:
            v = self.fn(*args)
        except (
            ArithmeticError,
            ValueError,
            TypeError,
            IndexError,
            RecursionError,
            AttributeError,
        ) as e:
            v = {"exception": type(e).__name__}
        return v, self.hits.copy()
