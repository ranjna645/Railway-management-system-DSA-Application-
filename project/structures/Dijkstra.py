# ============================================================
# PHASE 4 — Greedy Algorithm: Dijkstra's Shortest Path & Least Fare
# ============================================================
# Theoretical Foundation:
# Greedy choice property: At each step, Dijkstra's algorithm
# chooses the unvisited vertex with the minimum known distance/fare.
# Because edge weights (distance/fare) are strictly non-negative,
# once a vertex is visited, its shortest path is globally optimal.
# Time Complexity: O((V + E) log V) with Min-Heap priority queue.
# Space Complexity: O(V) for distances, previous pointers, and priority queue.
# ============================================================

import heapq
from typing import Dict, List, Set, Any, Optional

try:
    from .Graph import Graph
except (ImportError, ValueError):
    try:
        from Graph import Graph
    except ImportError:
        from structures.Graph import Graph

def dijkstra(graph: Graph, start: str, end: str, criterion: str = 'distance') -> Dict[str, Any]:
    """
    Executes Dijkstra's algorithm to find the optimal path between start and end.
    
    Args:
        graph: Graph object containing adjacency list
        start: Starting station name or code
        end: Destination station name or code
        criterion: 'distance' (km) or 'fare' (INR)
        
    Returns:
        Dict containing:
            distance: Total distance in km
            fare: Total fare in INR
            path: List of station names along the optimal route
            steps: Step-by-step trace of vertex explorations & edge relaxations
            visitedCount: Number of stations extracted from priority queue
            table: Summary of optimal metrics to all explored stations
    """
    distances: Dict[str, float] = {}
    fares: Dict[str, float] = {}
    previous: Dict[str, Optional[str]] = {}
    visited: Set[str] = set()
    steps: List[Dict[str, Any]] = []

    stations = graph.get_stations()
    for st in stations:
        distances[st] = float('inf')
        fares[st] = float('inf')
        previous[st] = None

    distances[start] = 0.0
    fares[start] = 0.0

    # Priority queue stores tuples: (priority_cost, current_station)
    # priority_cost is distance or fare depending on criterion
    pq: List[tuple] = [(0.0, start)]
    
    steps.append({
        "stepNumber": 1,
        "type": "INITIALIZE",
        "station": start,
        "description": f"Initialized source '{start}' with cost 0. All {len(stations)-1} other stations set to INF."
    })

    step_counter = 2

    while pq:
        curr_cost, current = heapq.heappop(pq)

        if current in visited:
            continue
        visited.add(current)

        steps.append({
            "stepNumber": step_counter,
            "type": "VISIT",
            "station": current,
            "currentDistance": distances[current],
            "currentFare": fares[current],
            "description": f"Extracted '{current}' from priority queue (Cost={curr_cost:.1f}, Dist={distances[current]:.1f} km, Fare=Rs.{fares[current]:.1f}). Marked as visited."
        })
        step_counter += 1

        if current == end:
            steps.append({
                "stepNumber": step_counter,
                "type": "TARGET_REACHED",
                "station": end,
                "description": f"Destination station '{end}' reached with confirmed optimal {criterion}!"
            })
            break

        # Edge relaxation
        for edge in graph.get_neighbors(current):
            neighbor = edge.to
            if neighbor in visited:
                continue

            new_dist = distances[current] + edge.distance
            new_fare = fares[current] + edge.fare

            # Determine if this edge provides a relaxation
            relaxed = False
            if criterion == 'fare':
                if new_fare < fares.get(neighbor, float('inf')):
                    relaxed = True
            else: # default: distance
                if new_dist < distances.get(neighbor, float('inf')):
                    relaxed = True

            if relaxed:
                old_dist = distances.get(neighbor, float('inf'))
                old_fare = fares.get(neighbor, float('inf'))
                distances[neighbor] = new_dist
                fares[neighbor] = new_fare
                previous[neighbor] = current

                priority_metric = new_fare if criterion == 'fare' else new_dist
                heapq.heappush(pq, (priority_metric, neighbor))

                steps.append({
                    "stepNumber": step_counter,
                    "type": "RELAX",
                    "from": current,
                    "to": neighbor,
                    "oldCost": f"{old_dist:.0f} km / Rs.{old_fare:.0f}" if old_dist != float('inf') else "INF",
                    "newCost": f"{new_dist:.0f} km / Rs.{new_fare:.0f}",
                    "description": f"Relaxed edge ({current} -> {neighbor}): updated dist={new_dist:.1f} km, fare=Rs.{new_fare:.1f} (via {current})."
                })
                step_counter += 1

    # Reconstruct optimal path from target to source
    path: List[str] = []
    cur: Optional[str] = end if end in distances and distances[end] != float('inf') else None
    while cur is not None:
        path.insert(0, cur)
        cur = previous.get(cur, None)

    is_valid_path = bool(path and path[0] == start)

    # Compile table summary
    table = []
    for st in sorted(stations):
        if distances[st] != float('inf'):
            table.append({
                "station": st,
                "distance": distances[st],
                "fare": fares[st],
                "previous": previous.get(st)
            })

    return {
        "success": is_valid_path,
        "criterion": criterion,
        "start": start,
        "end": end,
        "distance": distances.get(end, float('inf')) if is_valid_path else float('inf'),
        "fare": fares.get(end, float('inf')) if is_valid_path else float('inf'),
        "path": path if is_valid_path else [],
        "hops": len(path) - 1 if is_valid_path else 0,
        "steps": [s["description"] for s in steps],
        "detailedSteps": steps,
        "visitedCount": len(visited),
        "table": table
    }
