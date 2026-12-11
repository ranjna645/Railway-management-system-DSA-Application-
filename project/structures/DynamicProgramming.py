# ============================================================
# PHASE 4 — Dynamic Programming: Multi-Stop Routing & Cargo Optimization
# ============================================================
# Theoretical Foundation:
# Dynamic Programming applies to problems with:
#   1. Optimal Substructure: An optimal solution contains optimal
#      solutions to its subproblems.
#   2. Overlapping Subproblems: The same subproblems are visited
#      multiple times across different search paths.
#
# Solves two core railway optimization problems:
#   Problem A: Constrained Multi-Stop Journey (Hop/Layover constraints)
#              with 2D memoization state (Station, Required_Stops).
#   Problem B: Train Parcel Van Cargo Payload (0/1 Knapsack DP)
#              maximizing freight revenue under coach weight limit.
# ============================================================

import os
import sys
from typing import Dict, List, Set, Any, Tuple, Optional

_curr_dir = os.path.dirname(os.path.abspath(__file__))
_parent_dir = os.path.dirname(_curr_dir)
for p in (_curr_dir, _parent_dir):
    if p not in sys.path:
        sys.path.insert(0, p)

try:
    from ..phase_2.Graph import Graph
except (ImportError, ValueError):
    try:
        from phase_2.Graph import Graph
    except ImportError:
        try:
            from structures.Graph import Graph
        except ImportError:
            from Graph import Graph

# ------------------------------------------------------------
# PROBLEM A: Constrained Multi-Stop Route Optimization with DP Memo
# ------------------------------------------------------------
def min_cost_multi_stop(graph: Graph, start: str, end: str, min_stops: int = 2) -> Dict[str, Any]:
    """
    Computes the minimum-fare route from start to end with a constraint of
    at least `min_stops` intermediate stations, using DP with state memoization.
    
    DP State: (current_station, remaining_stops) -> (min_remaining_fare, subpath)
    """
    memo: Dict[Tuple[str, int], Tuple[float, List[str]]] = {}
    steps: List[Dict[str, Any]] = []
    memo_hits = [0]
    subproblems_evaluated = [0]

    steps.append({
        "type": "INIT",
        "description": f"Initialized Multi-Stop DP Route: Source='{start}', Target='{end}', Min Mandatory Intermediate Stops={min_stops}."
    })

    def dp_search(curr: str, stops_left: int, visited: Set[str]) -> Tuple[float, List[str]]:
        subproblems_evaluated[0] += 1
        memo_key = (curr, stops_left)

        # Base case: reached destination
        if curr == end:
            if stops_left <= 0:
                steps.append({
                    "type": "BASE_CASE_VALID",
                    "station": curr,
                    "description": f"Reached target '{end}' with constraint satisfied ({min_stops - stops_left} intermediate stops). Cost = 0."
                })
                return 0.0, [end]
            else:
                # Reached end too early without meeting stop constraint
                return float('inf'), []

        # Check memoization cache (overlapping subproblem)
        # Note: we can use memo cache when visited constraints don't create cycles
        if memo_key in memo:
            cached_cost, cached_path = memo[memo_key]
            # Verify cached path doesn't conflict with current visited set
            if not any(node in visited for node in cached_path[1:]):
                memo_hits[0] += 1
                steps.append({
                    "type": "MEMO_HIT",
                    "station": curr,
                    "stopsLeft": stops_left,
                    "cachedCost": cached_cost,
                    "description": f"Memo hit: Subproblem ({curr}, remaining_stops={stops_left}) already computed -> Cost Rs.{cached_cost:.0f}."
                })
                return cached_cost, list(cached_path)

        best_cost = float('inf')
        best_subpath: List[str] = []

        # Explore neighbors
        for edge in graph.get_neighbors(curr):
            neighbor = edge.to
            if neighbor in visited:
                continue

            visited.add(neighbor)
            next_stops_left = max(0, stops_left - 1) if neighbor != end else stops_left

            sub_cost, sub_path = dp_search(neighbor, next_stops_left, visited)
            visited.remove(neighbor)

            if sub_cost != float('inf'):
                total_edge_cost = edge.fare + sub_cost
                if total_edge_cost < best_cost:
                    best_cost = total_edge_cost
                    best_subpath = [curr] + sub_path
                    steps.append({
                        "type": "RELAX_STATE",
                        "from": curr,
                        "to": neighbor,
                        "fare": edge.fare,
                        "totalCost": best_cost,
                        "description": f"Updated DP optimal choice from '{curr}': next station '{neighbor}' (Leg fare Rs.{edge.fare:.0f}, Total cost Rs.{best_cost:.0f})."
                    })

        # Cache in memo table
        if best_cost != float('inf'):
            memo[memo_key] = (best_cost, best_subpath)

        return best_cost, best_subpath

    optimal_fare, optimal_path = dp_search(start, min_stops, {start})

    # Prepare memoization table export for UI / display
    memo_table_display = []
    for (st, s_left), (c, p) in memo.items():
        if c != float('inf'):
            memo_table_display.append({
                "station": st,
                "stopsRemaining": s_left,
                "optimalSubCost": c,
                "subpath": ' -> '.join(p)
            })

    return {
        "success": optimal_fare != float('inf'),
        "cost": optimal_fare if optimal_fare != float('inf') else 0.0,
        "path": optimal_path,
        "minStopsRequired": min_stops,
        "intermediateStopsCount": max(0, len(optimal_path) - 2),
        "memoHits": memo_hits[0],
        "subproblemsEvaluated": subproblems_evaluated[0],
        "memoTable": memo_table_display,
        "steps": [s["description"] for s in steps],
        "detailedSteps": steps
    }


# ------------------------------------------------------------
# PROBLEM B: Train Parcel Van 0/1 Knapsack Dynamic Programming
# ------------------------------------------------------------
def knapsack_cargo_optimization(cargo_items: List[Dict[str, Any]], capacity_kg: int = 600) -> Dict[str, Any]:
    """
    Solves 0/1 Knapsack DP for parcel van revenue optimization:
      Given N consignments with weights w_i and revenues v_i,
      maximize total revenue subject to total weight <= capacity_kg.
      
    Recurrence:
      DP[i][w] = max(DP[i-1][w], DP[i-1][w - w_i] + v_i)  for w >= w_i
      
    Returns:
      Dict with max revenue, selected items, weight utilized, and DP table slice.
    """
    n = len(cargo_items)
    # Discretize capacity step for clean table representation (step of 20 kg)
    step = 20
    capacity_steps = capacity_kg // step
    dp = [[0 for _ in range(capacity_steps + 1)] for _ in range(n + 1)]
    
    # Fill 2D DP Table
    for i in range(1, n + 1):
        item = cargo_items[i - 1]
        w_steps = (item["weight"] + step - 1) // step  # rounded up to step units
        val = item["value"]

        for w in range(capacity_steps + 1):
            # Option 1: Do not include item i
            dp[i][w] = dp[i - 1][w]
            # Option 2: Include item i if capacity allows
            if w >= w_steps:
                candidate = dp[i - 1][w - w_steps] + val
                if candidate > dp[i][w]:
                    dp[i][w] = candidate

    # Reconstruct optimal item set
    selected_items: List[Dict[str, Any]] = []
    unselected_items: List[Dict[str, Any]] = []
    curr_w = capacity_steps

    for i in range(n, 0, -1):
        if dp[i][curr_w] != dp[i - 1][curr_w]:
            item = cargo_items[i - 1]
            selected_items.append(item)
            w_steps = (item["weight"] + step - 1) // step
            curr_w -= w_steps
        else:
            unselected_items.append(cargo_items[i - 1])

    selected_items.reverse()
    unselected_items.reverse()

    total_weight = sum(item["weight"] for item in selected_items)
    total_revenue = sum(item["value"] for item in selected_items)
    utilization_pct = round((total_weight / capacity_kg) * 100.0, 1) if capacity_kg > 0 else 0.0

    # Build representative DP matrix display (sample of weight columns)
    weight_headers = [w * step for w in range(0, capacity_steps + 1, 3)]
    sample_table = []
    for i in range(n + 1):
        item_label = "0 (Initial)" if i == 0 else f"{i}. {cargo_items[i-1]['name'][:18]}"
        row_vals = [dp[i][w_kg // step] for w_kg in weight_headers]
        sample_table.append({
            "item": item_label,
            "values": row_vals
        })

    return {
        "maxRevenue": total_revenue,
        "totalWeightKg": total_weight,
        "capacityKg": capacity_kg,
        "utilizationPct": utilization_pct,
        "selectedCount": len(selected_items),
        "selectedItems": selected_items,
        "unselectedItems": unselected_items,
        "weightHeaders": weight_headers,
        "dpTableSample": sample_table
    }
