# ============================================================
# PHASE 1 — Iterative vs Recursive: Discount slab calculation
# ============================================================
# WHY compare: Sets up the recursion-cost vs iteration-cost
# trade-off before bigger recursive structures (trees, graphs,
# DP) appear in later phases. We count function calls to make
# the difference visible.
# ============================================================

from typing import Dict, Any, List

SLABS: List[Dict[str, float]] = [
    {"max": 100.0, "rate": 0.0},
    {"max": 300.0, "rate": 0.05},
    {"max": 500.0, "rate": 0.10},
    {"max": 1000.0, "rate": 0.15},
    {"max": float('inf'), "rate": 0.20},
]

def discount_iterative(fare: float) -> Dict[str, Any]:
    calls = 0
    remaining = fare
    discount = 0.0
    prev_max = 0.0

    for slab in SLABS:
        calls += 1
        slab_range = slab["max"] - prev_max
        amount_in_slab = min(remaining, slab_range)
        discount += amount_in_slab * slab["rate"]
        remaining -= amount_in_slab
        prev_max = slab["max"]
        if remaining <= 0:
            break

    return {"discount": discount, "calls": calls}

def discount_recursive(fare: float, slab_index: int = 0, prev_max: float = 0.0, calls: List[int] = None) -> Dict[str, Any]:
    if calls is None:
        calls = [0]
    calls[0] += 1

    if fare <= 0 or slab_index >= len(SLABS):
        return {"discount": 0.0, "calls": calls[0]}

    slab = SLABS[slab_index]
    slab_range = slab["max"] - prev_max
    amount_in_slab = min(fare, slab_range)
    discount = amount_in_slab * slab["rate"]
    remaining = fare - amount_in_slab

    if remaining <= 0:
        return {"discount": discount, "calls": calls[0]}

    rest = discount_recursive(remaining, slab_index + 1, slab["max"], calls)
    return {"discount": discount + rest["discount"], "calls": calls[0]}
