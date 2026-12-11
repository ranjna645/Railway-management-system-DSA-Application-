from typing import Dict, List, Set, Any, Optional
from .Graph import Graph

def dijkstra(graph: Graph, start: str, end: str) -> Dict[str, Any]:
    distances: Dict[str, float] = {}
    fares: Dict[str, float] = {}
    previous: Dict[str, Optional[str]] = {}
    visited: Set[str] = set()
    steps: List[str] = []

    stations = graph.get_stations()
    for st in stations:
        distances[st] = float('inf')
        fares[st] = float('inf')
        previous[st] = None

    distances[start] = 0.0
    fares[start] = 0.0
    steps.append(f"Initialize: distance to {start} = 0, all others = ∞")

    while len(visited) < len(stations):
        current: Optional[str] = None
        min_dist = float('inf')
        for st, dist in distances.items():
            if st not in visited and dist < min_dist:
                min_dist = dist
                current = st

        if current is None or current == end:
            break
        if min_dist == float('inf'):
            break

        visited.add(current)
        steps.append(f"Visit {current} (distance={distances[current]})")

        for edge in graph.get_neighbors(current):
            if edge.to in visited:
                continue
            new_dist = distances[current] + edge.distance
            new_fare = fares[current] + edge.fare
            if new_dist < distances.get(edge.to, float('inf')):
                distances[edge.to] = new_dist
                fares[edge.to] = new_fare
                previous[edge.to] = current
                steps.append(f"  Relax {current} → {edge.to}: dist={new_dist}, fare={new_fare}")

    path: List[str] = []
    cur: Optional[str] = end
    while cur is not None:
        path.insert(0, cur)
        cur = previous.get(cur, None)

    return {
        "distance": distances.get(end, float('inf')),
        "fare": fares.get(end, float('inf')),
        "path": path if (path and path[0] == start) else [],
        "steps": steps
    }
