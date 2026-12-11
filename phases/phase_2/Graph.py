# ============================================================
# PHASE 2 — Graph (Adjacency List): Railway network
# ============================================================
# WHY a Graph: Routes are many-to-many with weights (distance
# and fare) — not hierarchical at all. Only a graph represents
# them correctly. Stored as { station: [(neighbor, weight)] }.
# ============================================================

from typing import Dict, List, Set, Any, Optional

class GraphEdge:
    def __init__(self, to: str, distance: float, fare: float):
        self.to = to
        self.distance = distance
        self.fare = fare

    def to_dict(self) -> Dict[str, Any]:
        return {
            "to": self.to,
            "distance": self.distance,
            "fare": self.fare
        }

class Graph:
    def __init__(self):
        self.adj_list: Dict[str, List[GraphEdge]] = {}

    def add_station(self, name: str) -> None:
        if name not in self.adj_list:
            self.adj_list[name] = []

    def add_edge(self, from_st: str, to_st: str, distance: float, fare: float) -> None:
        self.add_station(from_st)
        self.add_station(to_st)
        self.adj_list[from_st].append(GraphEdge(to_st, distance, fare))
        self.adj_list[to_st].append(GraphEdge(from_st, distance, fare))

    def get_neighbors(self, station: str) -> List[GraphEdge]:
        return self.adj_list.get(station, [])

    def get_stations(self) -> List[str]:
        return sorted(list(self.adj_list.keys()))

    # BFS: returns { reachable, hops, path }
    def bfs(self, start: str, target: str) -> Dict[str, Any]:
        visited: Set[str] = {start}
        queue: List[Dict[str, Any]] = [{"station": start, "path": [start]}]

        while queue:
            curr = queue.pop(0)
            station = curr["station"]
            path = curr["path"]

            if station == target:
                return {"reachable": True, "hops": len(path) - 1, "path": path}

            for edge in self.get_neighbors(station):
                if edge.to not in visited:
                    visited.add(edge.to)
                    queue.append({"station": edge.to, "path": path + [edge.to]})

        return {"reachable": False, "hops": -1, "path": []}

    # DFS: returns reachable boolean + visited order
    def dfs(self, start: str, target: str) -> Dict[str, Any]:
        visited: Set[str] = set()
        visited_order: List[str] = []
        found = [False]

        def dfs_helper(station: str):
            if found[0] or station in visited:
                return
            visited.add(station)
            visited_order.append(station)
            if station == target:
                found[0] = True
                return
            for edge in self.get_neighbors(station):
                dfs_helper(edge.to)

        dfs_helper(start)
        return {"reachable": found[0], "visitedOrder": visited_order}

    def get_graph_data(self) -> Dict[str, Any]:
        stations = self.get_stations()
        edges = []
        seen = set()
        for src in self.adj_list:
            for e in self.adj_list[src]:
                edge_key = tuple(sorted([src, e.to]))
                if edge_key not in seen:
                    seen.add(edge_key)
                    edges.append({
                        "from": src,
                        "to": e.to,
                        "distance": e.distance,
                        "fare": e.fare
                    })
        return {"stations": stations, "edges": edges}

