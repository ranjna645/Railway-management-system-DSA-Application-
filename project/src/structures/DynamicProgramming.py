from typing import Dict, List, Set, Any
from .Graph import Graph

def min_cost_multi_stop(graph: Graph, start: str, end: str) -> Dict[str, Any]:
    memo: Dict[str, float] = {}
    steps: List[str] = []

    best_cost = [float('inf')]
    best_path = [[]]

    def find_path(current: str, target: str, visited: Set[str], path: List[str], cost: float, stops: int, memo_used: Dict[str, float], step_log: List[str]):
        if current == target:
            if stops >= 2 and cost < best_cost[0]:
                best_cost[0] = cost
                best_path[0] = list(path)
                step_log.append(f"Found path: {' → '.join(path)} cost={cost} stops={stops}")
            return

        key = current
        if key in memo_used:
            cached = memo_used[key]
            if cached == float('inf') or cost + cached >= best_cost[0]:
                return

        for edge in graph.get_neighbors(current):
            if edge.to in visited:
                continue
            visited.add(edge.to)
            path.append(edge.to)
            find_path(edge.to, target, visited, path, cost + edge.fare, stops + 1, memo_used, step_log)
            path.pop()
            visited.remove(edge.to)

        memo_used[key] = best_cost[0] - cost

    find_path(start, end, {start}, [start], 0.0, 0, memo, steps)

    return {
        "cost": best_cost[0],
        "path": best_path[0],
        "memo": memo,
        "steps": steps
    }
