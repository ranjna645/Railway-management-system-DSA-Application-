# ============================================================
# PHASE 4 — Optimization Analytics & Dataset Decision Engine
# Integrates Greedy (Dijkstra), Dynamic Programming (Multi-Stop & Knapsack),
# and Backtracking (Coach Berth Allocation) into fleet data analysis.
# ============================================================

from typing import Dict, List, Any, Optional
import time

from .Graph import Graph
from .Dijkstra import dijkstra
from .DynamicProgramming import min_cost_multi_stop, knapsack_cargo_optimization
from .Backtracking import allocate_group_seats, GroupMember
from data.phase4_dataset import CARGO_CONSIGNMENTS, STATION_DIRECTORY, NETWORK_EDGES, PRESET_GROUPS, PRESET_OCCUPIED_SEATS, TOTAL_COACH_SEATS

def build_network_graph() -> Graph:
    """Builds and returns the comprehensive 15-station railway graph."""
    g = Graph()
    for from_st, to_st, dist, fare, _ in NETWORK_EDGES:
        g.add_edge(from_st, to_st, dist, fare)
        # Also add by full station name if available
        from_name = STATION_DIRECTORY.get(from_st, {}).get("name", from_st)
        to_name = STATION_DIRECTORY.get(to_st, {}).get("name", to_st)
        if from_name != from_st and to_name != to_st:
            g.add_edge(from_name, to_name, dist, fare)
    return g

def analyze_phase4_dataset(trains: List[Any]) -> Dict[str, Any]:
    """
    Performs comprehensive dataset optimization analysis integrating
    all three Phase 4 algorithmic paradigms.
    """
    graph = build_network_graph()

    # 1. GREEDY ANALYSIS: Route Optimization across fleet corridors
    fleet_corridors = [
        {"from": "NDLS", "to": "BPL", "train": "Shatabdi Express (#12001)", "directDist": 705.0, "directFare": 1250.0},
        {"from": "NDLS", "to": "PNBE", "train": "Vande Bharat Express (#12424)", "directDist": 757.0, "directFare": 1750.0},
        {"from": "NDLS", "to": "SDAH", "train": "Garib Rath Express (#12259)", "directDist": 1450.0, "directFare": 850.0},
        {"from": "MAS", "to": "SBC", "train": "Brindavan Express (#12608)", "directDist": 360.0, "directFare": 550.0},
        {"from": "NDLS", "to": "TVC", "train": "Kerala Express (#12626)", "directDist": 3050.0, "directFare": 3100.0},
        {"from": "NDLS", "to": "BCT", "train": "Mumbai Rajdhani (#12951)", "directDist": 1384.0, "directFare": 2400.0}
    ]

    route_optimizations = []
    total_dist_savings = 0.0

    for c in fleet_corridors:
        dijk_dist = dijkstra(graph, c["from"], c["to"], criterion="distance")
        dijk_fare = dijkstra(graph, c["from"], c["to"], criterion="fare")
        dp_res = min_cost_multi_stop(graph, c["from"], c["to"], min_stops=2)

        dist_diff = c["directDist"] - dijk_dist["distance"]
        if dist_diff > 0:
            total_dist_savings += dist_diff

        route_optimizations.append({
            "corridor": f"{c['from']} -> {c['to']}",
            "train": c["train"],
            "direct": {"distance": c["directDist"], "fare": c["directFare"]},
            "greedyShortest": {
                "distance": dijk_dist["distance"],
                "fare": dijk_dist["fare"],
                "hops": dijk_dist["hops"],
                "path": dijk_dist["path"]
            },
            "greedyCheapest": {
                "distance": dijk_fare["distance"],
                "fare": dijk_fare["fare"],
                "hops": dijk_fare["hops"],
                "path": dijk_fare["path"]
            },
            "dpMultiStop": {
                "cost": dp_res["cost"],
                "path": dp_res["path"],
                "stops": dp_res["intermediateStopsCount"],
                "memoHits": dp_res["memoHits"]
            }
        })

    # 2. DYNAMIC PROGRAMMING ANALYSIS: Cargo Parcel Van Knapsack
    knapsack_res_600 = knapsack_cargo_optimization(CARGO_CONSIGNMENTS, capacity_kg=600)
    knapsack_res_800 = knapsack_cargo_optimization(CARGO_CONSIGNMENTS, capacity_kg=800)

    # 3. BACKTRACKING ANALYSIS: Fleet Seating Constraint Solver
    # Test group booking on trains with varying occupancy
    test_family = [
        GroupMember("G1", "Ramesh (Grandfather)", age=68, pref="LB"),
        GroupMember("G2", "Kavita (Grandmother)", age=65, pref="LB"),
        GroupMember("G3", "Vikas (Father)", age=42, pref="ANY"),
        GroupMember("G4", "Ananya (Child)", age=9, pref="ANY")
    ]

    seating_fleet_evaluations = []
    for t_num, occupied_list in PRESET_OCCUPIED_SEATS.items():
        bt_res = allocate_group_seats(test_family, set(occupied_list), total_seats=TOTAL_COACH_SEATS, require_contiguous=True)
        # Find train name
        matching_train = next((t.name for t in trains if getattr(t, 'number', None) == t_num), f"Train #{t_num}")
        seating_fleet_evaluations.append({
            "trainNumber": t_num,
            "trainName": matching_train,
            "preOccupiedSeatsCount": len(occupied_list),
            "occupancyPct": round((len(occupied_list) / TOTAL_COACH_SEATS) * 100.0, 1),
            "allocationSuccess": bt_res["success"],
            "backtracksPerformed": bt_res["backtrackCount"],
            "allocatedBerths": [f"{a['passengerName']} -> Seat {a['seatNumber']} ({a['berthType']})" for a in bt_res["allocations"]] if bt_res["success"] else []
        })

    # 4. ALGORITHMIC PARADIGM COMPARISON MATRIX
    paradigm_comparison = [
        {
            "paradigm": "Greedy Approach (Dijkstra)",
            "problem": "Single-Source Shortest Distance / Minimum Fare Pathfinding",
            "timeComplexity": "O((V + E) log V)",
            "spaceComplexity": "O(V)",
            "optimalityGuarantee": "Globally Optimal (Non-negative edge weights)",
            "pruningStrategy": "Priority queue extraction of minimum-cost unvisited vertex",
            "railwayDomainUse": "Network route calculation, bypass routing, mileage optimization"
        },
        {
            "paradigm": "Dynamic Programming (Multi-Stop & Knapsack)",
            "problem": "Constrained Multi-Stop Layover Planning & Parcel Van Capacity (0/1)",
            "timeComplexity": "O(V · K + E) [Multi-Stop] / O(N · W) [Knapsack]",
            "spaceComplexity": "O(V · K) memo / O(N · W) table",
            "optimalityGuarantee": "Globally Optimal via Bellman principle of optimality",
            "pruningStrategy": "Overlapping subproblem memoization and state caching",
            "railwayDomainUse": "Multi-hub business journeys, freight revenue maximization, express van loading"
        },
        {
            "paradigm": "Backtracking (Constraint Satisfaction)",
            "problem": "Contiguous Group Seat & Coach Berth Allocation with Senior Citizen Rule",
            "timeComplexity": "O(S^k) worst-case, O(S · k) pruned average",
            "spaceComplexity": "O(k) recursion call stack",
            "optimalityGuarantee": "Guaranteed Feasible Solution or Provable Infeasibility",
            "pruningStrategy": "Constraint checking (contiguity, age-berth priority, occupancy) with instant rollback",
            "railwayDomainUse": "Family coach booking, coupe berth grouping, senior passenger safety"
        }
    ]

    return {
        "fleetCorridorsCount": len(fleet_corridors),
        "totalDistanceSavingsKm": round(total_dist_savings, 1),
        "routeOptimizations": route_optimizations,
        "cargoOptimization": {
            "capacity600": knapsack_res_600,
            "capacity800": knapsack_res_800
        },
        "seatingEvaluations": seating_fleet_evaluations,
        "paradigmComparison": paradigm_comparison,
        "stations": STATION_DIRECTORY
    }

def run_decision_simulation(
    origin: str,
    destination: str,
    group_members_data: List[Dict[str, Any]],
    cargo_capacity_kg: int = 600,
    min_stops: int = 2
) -> Dict[str, Any]:
    """
    Executes an end-to-end multi-algorithmic decision simulation:
      1. Dijkstra Greedy route (distance and fare)
      2. Dynamic Programming Multi-Stop route
      3. Dynamic Programming 0/1 Knapsack Cargo payload
      4. Backtracking Coach Seating allocation
      5. Synthesized Decision Recommendation report
    """
    graph = build_network_graph()

    # 1. Dijkstra Routes
    dijk_dist = dijkstra(graph, origin, destination, criterion="distance")
    dijk_fare = dijkstra(graph, origin, destination, criterion="fare")

    # 2. DP Multi-Stop Route
    dp_route = min_cost_multi_stop(graph, origin, destination, min_stops=min_stops)

    # 3. Knapsack Cargo Optimization
    cargo_res = knapsack_cargo_optimization(CARGO_CONSIGNMENTS, capacity_kg=cargo_capacity_kg)

    # 4. Backtracking Coach Seating
    group = [GroupMember(m.get("id", f"G{i+1}"), m.get("name", f"Passenger {i+1}"), m.get("age", 30), m.get("pref", "ANY")) for i, m in enumerate(group_members_data)]
    # Use standard 25% occupancy for simulation
    sim_occupied = {1, 2, 5, 6, 13, 14}
    seating_res = allocate_group_seats(group, sim_occupied, total_seats=TOTAL_COACH_SEATS, require_contiguous=True)

    # 5. Synthesized Decision Engine Logic
    recommendations = []
    if dijk_dist["success"]:
        recommendations.append({
            "criterion": "Fastest Track Route (Shortest Distance)",
            "algorithm": "Greedy (Dijkstra)",
            "metric": f"{dijk_dist['distance']} km",
            "fare": f"Rs.{dijk_dist['fare']:.2f}",
            "path": ' -> '.join(dijk_dist["path"]),
            "badge": "Speed Priority"
        })

    if dijk_fare["success"]:
        recommendations.append({
            "criterion": "Budget Route (Cheapest Direct Rail)",
            "algorithm": "Greedy (Dijkstra Fare)",
            "metric": f"Rs.{dijk_fare['fare']:.2f}",
            "distance": f"{dijk_fare['distance']} km",
            "path": ' -> '.join(dijk_fare["path"]),
            "badge": "Budget Priority"
        })

    if dp_route["success"]:
        recommendations.append({
            "criterion": f"Tourist / Multi-Stop Itinerary ({dp_route['intermediateStopsCount']} stops)",
            "algorithm": "Dynamic Programming",
            "metric": f"Rs.{dp_route['cost']:.2f}",
            "path": ' -> '.join(dp_route["path"]),
            "badge": "Multi-Stop DP"
        })

    return {
        "origin": origin,
        "destination": destination,
        "originName": STATION_DIRECTORY.get(origin, {}).get("name", origin),
        "destinationName": STATION_DIRECTORY.get(destination, {}).get("name", destination),
        "dijkstraDistance": dijk_dist,
        "dijkstraFare": dijk_fare,
        "dpMultiStop": dp_route,
        "cargoKnapsack": cargo_res,
        "seatingBacktrack": seating_res,
        "recommendations": recommendations,
        "summary": {
            "shortestDistanceKm": dijk_dist.get("distance", 0),
            "cheapestFareInr": dijk_fare.get("fare", 0),
            "multiStopCostInr": dp_route.get("cost", 0),
            "maxCargoRevenueInr": cargo_res["maxRevenue"],
            "groupSeated": seating_res["success"],
            "allocatedSeatsCount": len(seating_res["allocations"])
        }
    }
