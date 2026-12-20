"""Compare univariate rational functions or equation solution sets over the reals."""
import argparse
import ast
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
import sympy as sp

X = sp.Symbol("x", real=True)


def pair(text):
    # Retain the original domain separately, even for x/x and zero powers.
    if len(text) > 240 or not re.fullmatch(r"[ x0-9.()+*/^-]+", text):
        raise ValueError("Use x, decimal numbers, parentheses, +, -, *, /, ^")
    tree = ast.parse(text.replace("^", "**").strip(), mode="eval")
    if len(list(ast.walk(tree))) > 90:
        raise ValueError("Split this expression into smaller steps")
    holes = sp.S.EmptySet

    def visit(node):
        nonlocal holes
        if isinstance(node, ast.Constant) and type(node.value) in (float, int):
            raw = ast.get_source_segment(text.replace("^", "**").strip(), node)
            if len(raw) <= 18:
                return sp.Rational(raw), 0
        if isinstance(node, ast.Name) and node.id == "x":
            return X, 1
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
            value, weight = visit(node.operand)
            return (-value if isinstance(node.op, ast.USub) else value), weight
        if isinstance(node, ast.BinOp):
            a, u = visit(node.left)
            if isinstance(node.op, ast.Pow):
                r = node.right
                if not isinstance(r, ast.Constant) or type(r.value) is not int or not 0 <= r.value <= 12:
                    raise ValueError("Use a nonnegative integer power from 0 to 12")
                if u * r.value > 16 or (r.value > 1 and any(isinstance(t,ast.Pow) for t in ast.walk(node.left))):
                    raise ValueError("Degree or power too high")
                return a ** r.value, u * r.value
            b, v = visit(node.right)
            if u+v > 16:
                raise ValueError("Reduce complexity")
            if isinstance(node.op, ast.Add):
                return a+b, u+v
            if isinstance(node.op, ast.Sub):
                return a-b, u+v
            if isinstance(node.op, ast.Mult):
                return a*b, u+v
            if isinstance(node.op, ast.Div):
                polynomial = sp.cancel(b).as_numer_denom()[0]
                if polynomial == 0:
                    raise ValueError("Division by zero")
                holes = holes.union(sp.solveset(polynomial, X, domain=sp.S.Reals))
                return a/b, u+v
        raise ValueError("Unsupported input")
    value, _ = visit(tree.body)
    return sp.cancel(value), holes


def read(text):
    parts = text.split("=")
    if len(parts) == 1:
        return pair(parts[0])
    if len(parts) != 2:
        raise ValueError("Only one equality per equation")
    a, h = pair(parts[0])
    b, k = pair(parts[1])
    holes = h.union(k)
    numer = sp.cancel(a-b).as_numer_denom()[0]
    return sp.solveset(numer, X, domain=sp.S.Reals) - holes, holes


def compare(before, after):
    eq = "=" in before
    if eq != ("=" in after):
        raise ValueError("Compare two expressions or two equations")
    a, h = read(before)
    b, k = read(after)
    diff = a.symmetric_difference(b) if eq else sp.cancel(a-b)
    undecided = any(t.has(sp.ConditionSet) for t in (a, b, h, k))
    changed = h.symmetric_difference(k)
    match = diff.is_empty if eq else (diff == 0)
    if undecided or match is None:
        verdict = "REVIEW"
    elif not match:
        verdict = "FAIL"
    elif changed.is_empty is not True:
        verdict = "DOMAIN"
    else:
        verdict = "PASS"
    return dict(verdict=verdict, mode="solutions" if eq else "identity",
                before=str(a), after=str(b), excluded_before=str(h), excluded_after=str(k),
                difference=str(diff))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before")
    parser.add_argument("after")
    args = parser.parse_args()
    try:
        result = compare(args.before, args.after)
    except (ValueError, SyntaxError, ArithmeticError, NotImplementedError) as exc:
        result = dict(verdict="REVIEW", error=str(exc))
    print(json.dumps(result, ensure_ascii=False))
    raise SystemExit(0 if result["verdict"] == "PASS" else 1)
