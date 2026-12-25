"""Structural facts only. The analyzer never imports target modules."""

import ast
from dataclasses import dataclass


@dataclass
class Model:
    name: str
    names: list[str]
    kinds: list[str]
    constants: list
    conditions: list[dict]
    calls: list[str]
    raises: list[int]
    lines: list[int]


def analyze(source: str) -> Model:
    tree = ast.parse(source)
    if len(tree.body) != 1 or not isinstance(tree.body[0], ast.FunctionDef):
        raise ValueError("expected one synchronous function")
    f = tree.body[0]
    a = f.args
    kinds = [ast.unparse(arg.annotation) if arg.annotation else "" for arg in a.args]
    if (
        f.decorator_list
        or a.defaults
        or a.kwonlyargs
        or a.posonlyargs
        or a.kwarg
        or a.vararg
        or not 1 <= len(kinds) <= 3
        or set(kinds) - {"int", "str", "list[int]", "bool"}
    ):
        raise ValueError("unsupported signature")
    nodes = list(ast.walk(f))
    if any(
        isinstance(
            n,
            (
                ast.FunctionDef,
                ast.ClassDef,
                ast.AsyncFunctionDef,
                ast.Yield,
                ast.YieldFrom,
                ast.Lambda,
                ast.Match,
                ast.Import,
                ast.ImportFrom,
                ast.Await,
                ast.Global,
                ast.Nonlocal,
            ),
        )
        for n in nodes[1:]
    ):
        raise ValueError("unsupported dynamic or nested construct")
    conditions = []

    def visit(n, parents):
        if isinstance(n, (ast.If, ast.While, ast.For)):
            conditions.append(
                {
                    "line": n.lineno,
                    "kind": type(n).__name__,
                    "predicate": ast.unparse(
                        n.iter if isinstance(n, ast.For) else n.test
                    ),
                    "parents": parents,
                }
            )
            parents = parents + [n.lineno]
        for child in ast.iter_child_nodes(n):
            visit(child, parents)

    visit(f, [])
    constants = [
        n.value
        for n in nodes
        if isinstance(n, ast.Constant) and type(n.value) in (str, int)
    ]
    constants.extend(
        -n.operand.value
        for n in nodes
        if isinstance(n, ast.UnaryOp)
        and isinstance(n.op, ast.USub)
        and isinstance(n.operand, ast.Constant)
        and type(n.operand.value) is int
    )
    return Model(
        f.name,
        [arg.arg for arg in a.args],
        kinds,
        constants,
        conditions,
        sorted({ast.unparse(n.func) for n in nodes if isinstance(n, ast.Call)}),
        [n.lineno for n in nodes if isinstance(n, ast.Raise)],
        sorted({n.lineno for n in nodes[1:] if isinstance(n, ast.stmt)}),
    )
