# ============================================================
# PHASE 1 — Stack-based Postfix Evaluation: Fare calculation
# ============================================================
# WHY postfix: Fare formulas mix operator precedence and
# brackets (e.g. "base + distance * rate - discount"). Postfix
# removes ambiguity so evaluation is one clean left-to-right
# pass using a stack.
# ============================================================

import os
import sys
import re
from typing import List, Dict, Tuple, Any

_curr_dir = os.path.dirname(os.path.abspath(__file__))
_parent_dir = os.path.dirname(_curr_dir)
for p in (_curr_dir, _parent_dir):
    if p not in sys.path:
        sys.path.insert(0, p)

try:
    from .Stack import Stack
except (ImportError, ValueError):
    try:
        from Stack import Stack
    except ImportError:
        from phase_1.Stack import Stack

def precedence(op: str) -> int:
    if op in ('+', '-'):
        return 1
    if op in ('*', '/'):
        return 2
    return 0

def is_operator(c: str) -> bool:
    return c in ('+', '-', '*', '/')

def is_operand(c: str) -> bool:
    return bool(re.match(r'[a-zA-Z0-9.]', c))

def infix_to_postfix(expr: str) -> List[str]:
    output: List[str] = []
    op_stack = Stack[str]()
    i = 0

    while i < len(expr):
        c = expr[i]

        if c == ' ':
            i += 1
            continue

        if is_operand(c):
            operand = ''
            while i < len(expr) and is_operand(expr[i]):
                operand += expr[i]
                i += 1
            output.append(operand)
            continue

        if c == '(':
            op_stack.push(c)
            i += 1
            continue

        if c == ')':
            while not op_stack.is_empty() and op_stack.peek() != '(':
                output.append(op_stack.pop())
            op_stack.pop()  # discard '('
            i += 1
            continue

        if is_operator(c):
            while (not op_stack.is_empty() and 
                   op_stack.peek() != '(' and 
                   precedence(op_stack.peek()) >= precedence(c)):
                output.append(op_stack.pop())
            op_stack.push(c)
            i += 1
            continue

        i += 1

    while not op_stack.is_empty():
        output.append(op_stack.pop())

    return output

def evaluate_postfix(postfix: List[str], vars_map: Dict[str, float]) -> float:
    eval_stack = Stack[float]()

    for token in postfix:
        if is_operator(token):
            b = eval_stack.pop()
            a = eval_stack.pop()
            if b is None or a is None:
                continue
            if token == '+':
                eval_stack.push(a + b)
            elif token == '-':
                eval_stack.push(a - b)
            elif token == '*':
                eval_stack.push(a * b)
            elif token == '/':
                eval_stack.push(a / b if b != 0 else 0.0)
        else:
            if token in vars_map:
                val = vars_map[token]
            else:
                try:
                    val = float(token)
                except ValueError:
                    val = 0.0
            eval_stack.push(val)

    res = eval_stack.pop()
    return res if res is not None else 0.0

def calculate_fare(formula: str, vars_map: Dict[str, float]) -> Dict[str, Any]:
    postfix = infix_to_postfix(formula)
    result = evaluate_postfix(postfix, vars_map)
    return {"postfix": postfix, "result": result}
