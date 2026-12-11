# ============================================================
# SRMS ENGINE — Central controller tying all phases together (Python)
# ============================================================

import time
import random
from typing import Dict, List, Set, Any, Optional

from structures.LinkedList import LinkedList, Passenger
from structures.Stack import Stack, StackAction
from structures.Queue import Queue
from structures.BinarySearchTree import BinarySearchTree, TrainRecord
from structures.BinaryTree import BinaryTree, TreeData, TreeNode
from structures.Graph import Graph
from structures.MinHeap import MinHeap, HeapItem
from structures.PostfixCalculator import calculate_fare
from structures.DiscountCalc import discount_iterative, discount_recursive
from structures.Searching import linear_search_by_name, binary_search_by_number, binary_search_by_name
from structures.Sorting import merge_sort_with_steps, quick_sort, insertion_sort, sort_by_fare, sort_by_departure, sort_by_number, sort_by_name
from structures.MinHeap import MinHeap, HeapItem, PriorityProcessor, PRIORITY_LABELS
from structures.Dijkstra import dijkstra
from structures.DynamicProgramming import min_cost_multi_stop, knapsack_cargo_optimization
from structures.Backtracking import allocate_group_seats, GroupMember
from structures.Analytics import analyze_train_fleet, filter_and_sort_trains, benchmark_algorithms
from structures.GreedyScheduler import TrainSchedule, greedy_activity_selection, greedy_platform_allocation, greedy_fractional_knapsack
from data.phase4_dataset import CARGO_CONSIGNMENTS, STATION_DIRECTORY, PRESET_GROUPS, PRESET_OCCUPIED_SEATS

from data.seedData import TRAINS, STATION_TREE, GRAPH_EDGES

class SRMSEngine:
    def __init__(self):
        # Phase 1 structures
        self.passenger_lists: Dict[int, LinkedList[Passenger]] = {}
        self.undo_stack: Stack[StackAction] = Stack()
        self.waitlist_queue: Queue[Passenger] = Queue()

        # Phase 2 structures
        self.bst: BinarySearchTree = BinarySearchTree()
        self.station_tree: BinaryTree = BinaryTree()
        self.graph: Graph = Graph()

        # Phase 3 structures
        self.waitlist_heap: MinHeap = MinHeap()
        self.all_trains: List[TrainRecord] = []

        # State
        self.seat_counters: Dict[int, int] = {}

        self.seed()

    def seed(self) -> None:
        from structures.LinkedList import LinkedList
        # Seed all trains list
        for t in TRAINS:
            self.all_trains.append(t)
            self.passenger_lists[t.number] = LinkedList()
            self.seat_counters[t.number] = 0

        # Insert into BST in balanced order
        sorted_trains = sorted(TRAINS, key=lambda x: x.number)
        def insert_median(arr):
            if not arr:
                return
            mid = len(arr) // 2
            self.bst.insert(arr[mid])
            insert_median(arr[:mid])
            insert_median(arr[mid+1:])

        insert_median(sorted_trains)


        # Seed station tree
        for node in STATION_TREE:
            self.station_tree.root = self.station_tree.insert(self.station_tree.root, node)

        # Seed graph
        for from_st, to_st, dist, fare in GRAPH_EDGES:
            self.graph.add_edge(from_st, to_st, dist, fare)

        try:
            from data.phase4_dataset import NETWORK_EDGES, STATION_DIRECTORY
            for from_code, to_code, dist, fare, _ in NETWORK_EDGES:
                self.graph.add_edge(from_code, to_code, dist, fare)
                from_name = STATION_DIRECTORY.get(from_code, {}).get("name", from_code)
                to_name = STATION_DIRECTORY.get(to_code, {}).get("name", to_code)
                if from_name != from_code and to_name != to_code:
                    self.graph.add_edge(from_name, to_name, dist, fare)
        except Exception:
            pass

        # Seed initial Phase 3 priority waitlist heap items (covering all 5 priority levels)
        try:
            from data.seedData import PHASE3_HEAP_ITEMS
            if PHASE3_HEAP_ITEMS:
                for idx in [0, 5, 10, 15, 20]:
                    if idx < len(PHASE3_HEAP_ITEMS):
                        self.waitlist_heap.push(PHASE3_HEAP_ITEMS[idx])
        except Exception:
            pass


    # ===== PHASE 1: Booking & Cancellation =====

    def book_ticket(self, train_number: int, name: str, age: int, priority: int = 5) -> Dict[str, Any]:
        train = self.bst.search(train_number)
        if not train:
            return {"success": False, "message": f"Train {train_number} not found", "waitlisted": False}

        p_list = self.passenger_lists[train_number]
        seat_counter = self.seat_counters[train_number]
        confirmed_count = p_list.size

        now = time.time()
        passenger = Passenger(
            id=f"P{int(now * 1000)}{random.randint(100, 999)}",
            name=name,
            age=age,
            seat_number=0,
            status="confirmed",
            priority=priority,
            booked_at=now
        )

        if confirmed_count < train.total_seats:
            passenger.seat_number = seat_counter + 1
            self.seat_counters[train_number] = seat_counter + 1
            p_list.insert(passenger)
            train.available_seats -= 1

            self.undo_stack.push(StackAction(
                action_type="book",
                description=f"Booked {name} on train {train_number}, seat {passenger.seat_number}",
                timestamp=now,
                passenger_id=passenger.id,
                train_id=str(train_number),
                seat_number=passenger.seat_number
            ))

            return {
                "success": True,
                "message": f"Confirmed: {name} -> seat {passenger.seat_number} on {train.name}",
                "passenger": passenger.to_dict(),
                "seatNumber": passenger.seat_number,
                "waitlisted": False
            }

        # Waitlist
        passenger.status = "waitlisted"
        self.waitlist_queue.enqueue(passenger)
        self.waitlist_heap.push(HeapItem(
            item_id=passenger.id,
            name=name,
            priority=priority,
            booked_at=now
        ))

        self.undo_stack.push(StackAction(
            action_type="book",
            description=f"Waitlisted {name} on train {train_number}",
            timestamp=now,
            passenger_id=passenger.id,
            train_id=str(train_number)
        ))

        return {
            "success": True,
            "message": f"Waitlisted: {name} (position {self.waitlist_queue.size})",
            "passenger": passenger.to_dict(),
            "waitlisted": True
        }

    def cancel_ticket(self, train_number: int, passenger_id: str) -> Dict[str, Any]:
        train = self.bst.search(train_number)
        if not train:
            return {"success": False, "message": f"Train {train_number} not found"}

        p_list = self.passenger_lists[train_number]
        removed = p_list.delete(lambda p: p.id == passenger_id)

        if not removed:
            return {"success": False, "message": f"Passenger {passenger_id} not found on train {train_number}"}

        train.available_seats += 1
        promoted: Optional[Passenger] = None

        if not self.waitlist_queue.is_empty():
            promoted = self.waitlist_queue.dequeue()
            if promoted:
                promoted.status = 'confirmed'
                seat_counter = self.seat_counters[train_number]
                promoted.seat_number = seat_counter + 1
                self.seat_counters[train_number] = seat_counter + 1
                p_list.insert(promoted)
                train.available_seats -= 1

                # Filter from heap
                self.waitlist_heap.items = [h for h in self.waitlist_heap.items if h.id != promoted.id]
                items = list(self.waitlist_heap.items)
                self.waitlist_heap = MinHeap()
                for item in items:
                    self.waitlist_heap.push(item)

        now = time.time()
        self.undo_stack.push(StackAction(
            action_type="cancel",
            description=f"Cancelled {removed.name} on train {train_number}",
            timestamp=now,
            passenger_id=removed.id,
            train_id=str(train_number),
            seat_number=removed.seat_number
        ))

        msg = f"Cancelled {removed.name}. "
        if promoted:
            msg += f"Promoted {promoted.name} from waitlist -> seat {promoted.seat_number}"
        else:
            msg += "No waitlist to promote"

        return {
            "success": True,
            "message": msg,
            "promoted": promoted.to_dict() if promoted else None
        }

    def undo_last_action(self) -> Dict[str, Any]:
        action = self.undo_stack.pop()
        if not action:
            return {"success": False, "message": "Nothing to undo"}

        if action.type == 'book':
            train_num = int(action.train_id)
            p_list = self.passenger_lists.get(train_num)
            removed = p_list.delete(lambda p: p.id == action.passenger_id) if p_list else None
            train = self.bst.search(train_num)
            if train and removed:
                if removed.status == 'confirmed':
                    train.available_seats += 1
                else:
                    items = [p for p in self.waitlist_queue.to_list() if p.id != removed.id]
                    self.waitlist_queue = Queue()
                    for p in items:
                        self.waitlist_queue.enqueue(p)
            return {"success": True, "message": f"Undone: {action.description}"}

        if action.type == 'cancel':
            return {"success": True, "message": f"Undone: {action.description} (re-booking not supported in demo)"}

        return {"success": False, "message": "Unknown action"}

    def get_passengers(self, train_number: int) -> List[Dict[str, Any]]:
        p_list = self.passenger_lists.get(train_number)
        return [p.to_dict() for p in p_list.traverse()] if p_list else []

    def get_undo_history(self) -> List[Dict[str, Any]]:
        return [a.to_dict() for a in self.undo_stack.to_list()]

    def get_waitlist_queue(self) -> List[Dict[str, Any]]:
        return [p.to_dict() for p in self.waitlist_queue.to_list()]

    # ===== PHASE 1: Fare Calculation =====

    def calculate_fare_with_discount(self, train_number: int, discount_percent: float = 0) -> Dict[str, Any]:
        train = self.bst.search(train_number)
        if not train:
            return {"postfix": [], "fare": 0, "discount": 0, "finalFare": 0, "iterativeCalls": 0, "recursiveCalls": 0}

        formula = 'base + distance * rate - discount'
        vars_map = {
            "base": train.base_fare,
            "distance": train.distance,
            "rate": 0.5,
            "discount": (train.base_fare * discount_percent) / 100.0
        }

        calc_res = calculate_fare(formula, vars_map)
        postfix = calc_res["postfix"]
        result = calc_res["result"]

        iter_res = discount_iterative(result)
        rec_res = discount_recursive(result)

        return {
            "postfix": postfix,
            "fare": result,
            "discount": iter_res["discount"],
            "finalFare": result - iter_res["discount"],
            "iterativeCalls": iter_res["calls"],
            "recursiveCalls": rec_res["calls"]
        }

    # ===== PHASE 2: Station Tree & Graph =====

    def get_station_tree_in_order(self) -> List[Dict[str, Any]]:
        nodes = self.station_tree.in_order(self.station_tree.root)
        return [n.to_dict() for n in nodes]

    def get_station_tree_level_order(self) -> List[Dict[str, Any]]:
        nodes = self.station_tree.level_order()
        return [n.to_dict() for n in nodes]

    def search_train_bst(self, number: int) -> Dict[str, Any]:
        res = self.bst.search_with_steps(number)
        return {
            "record": res["record"].to_dict() if res["record"] else None,
            "steps": res["steps"],
            "path": res.get("path", [])
        }

    def insert_train_bst(self, number: int, name: str, source: str, destination: str) -> Dict[str, Any]:
        existing = self.bst.search(number)
        if existing:
            return {"success": False, "message": f"Train {number} already exists in BST!"}

        t = TrainRecord(number, name, source, destination, "10:00", "18:00", 1200.0, 50, 45, 500.0)
        self.bst.insert(t)
        self.all_trains.append(t)
        from structures.LinkedList import LinkedList
        self.passenger_lists[number] = LinkedList()
        self.seat_counters[number] = 0
        return {"success": True, "message": f"Successfully inserted Train #{number} ({name}) into BST!"}


    def delete_train_bst(self, number: int) -> Dict[str, Any]:
        success = self.bst.delete(number)
        if success:
            self.all_trains = [t for t in self.all_trains if t.number != number]
            return {"success": True, "message": f"Successfully deleted Train #{number} from BST!"}
        return {"success": False, "message": f"Train #{number} not found in BST!"}


    def bfs_reachability(self, start: str, end: str) -> Dict[str, Any]:
        return self.graph.bfs(start, end)

    def dfs_reachability(self, start: str, end: str) -> Dict[str, Any]:
        return self.graph.dfs(start, end)

    def get_graph_stations(self) -> List[str]:
        return self.graph.get_stations()

    # ===== PHASE 3: Searching & Sorting =====

    def search_train(self, by_name: str, by_number: int) -> Dict[str, Any]:
        linear = linear_search_by_name(self.all_trains, by_name)
        sorted_by_number = quick_sort(list(self.all_trains), lambda a, b: a.number - b.number)
        binary_number = binary_search_by_number(sorted_by_number, by_number)
        binary_name = binary_search_by_name(self.all_trains, by_name)
        merge_sort_res = merge_sort_with_steps(list(self.all_trains), key_fn=lambda t: t.number)
        sorted_by_fare = quick_sort(list(self.all_trains), sort_by_fare)
        sorted_by_departure = quick_sort(list(self.all_trains), sort_by_departure)

        return {
            "linear": {
                "result": linear["result"].to_dict() if linear["result"] else None,
                "steps": linear["steps"]
            },
            "binary": {
                "result": binary_number["result"].to_dict() if binary_number["result"] else None,
                "steps": binary_number["steps"],
                "path": binary_number.get("path", [])
            },
            "binaryName": {
                "result": binary_name["result"].to_dict() if binary_name["result"] else None,
                "steps": binary_name["steps"],
                "path": binary_name.get("path", []),
                "sortedTrains": [t.to_dict() for t in binary_name.get("sortedTrains", [])]
            },
            "mergeSort": {
                "sortedTrains": [t.to_dict() for t in merge_sort_res["sortedTrains"]],
                "steps": merge_sort_res["steps"],
                "totalSteps": merge_sort_res["totalSteps"]
            },
            "sortedByFare": [t.to_dict() for t in sorted_by_fare],
            "sortedByDeparture": [t.to_dict() for t in sorted_by_departure]
        }

    def sort_trains_merge_sort(self, by_field: str = 'number') -> Dict[str, Any]:
        if by_field == 'name':
            key_fn = lambda t: t.name.lower()
        elif by_field == 'baseFare':
            key_fn = lambda t: t.base_fare
        elif by_field == 'distance':
            key_fn = lambda t: t.distance
        else:
            key_fn = lambda t: t.number

        res = merge_sort_with_steps(list(self.all_trains), key_fn=key_fn)
        return {
            "initialTrains": [t.to_dict() for t in self.all_trains],
            "sortedTrains": [t.to_dict() for t in res["sortedTrains"]],
            "steps": res["steps"],
            "totalSteps": res["totalSteps"],
            "byField": by_field
        }

    def search_train_by_number_binary(self, number: int) -> Dict[str, Any]:
        res = binary_search_by_number(self.all_trains, number)
        return {
            "result": res["result"].to_dict() if res["result"] else None,
            "steps": res["steps"],
            "path": res.get("path", []),
            "sortedTrains": [t.to_dict() for t in res.get("sortedTrains", [])]
        }

    def search_train_by_name_binary(self, name: str) -> Dict[str, Any]:
        res = binary_search_by_name(self.all_trains, name)
        return {
            "result": res["result"].to_dict() if res["result"] else None,
            "steps": res["steps"],
            "path": res.get("path", []),
            "sortedTrains": [t.to_dict() for t in res.get("sortedTrains", [])]
        }

    def sort_waitlist_by_priority(self) -> List[Dict[str, Any]]:
        waitlist = self.waitlist_queue.to_list()
        sorted_wl = insertion_sort(waitlist, lambda a, b: a.priority - b.priority)
        return [p.to_dict() for p in sorted_wl]

    def push_waitlist_priority(self, name: str, priority: int) -> None:
        now = time.time()
        self.waitlist_heap.push(HeapItem(
            item_id=f"W{int(now * 1000)}{random.randint(100, 999)}",
            name=name,
            priority=priority,
            booked_at=now
        ))

    def pop_waitlist_priority(self) -> Dict[str, Any]:
        popped_order: List[HeapItem] = []
        temp_heap = MinHeap()
        temp_heap.items = list(self.waitlist_heap.items)

        while temp_heap.size > 0:
            p = temp_heap.pop()
            if p:
                popped_order.append(p)

        return {
            "poppedOrder": [p.to_dict() for p in popped_order],
            "heap": [h.to_dict() for h in self.waitlist_heap.items]
        }

    def get_heap_items(self) -> List[Dict[str, Any]]:
        return [h.to_dict() for h in self.waitlist_heap.items]

    def clear_heap(self) -> None:
        self.waitlist_heap = MinHeap()

    def get_phase3_analytics(self) -> Dict[str, Any]:
        return analyze_train_fleet(self.all_trains, self.waitlist_heap.items)

    def filter_phase3_trains(self, filters: Dict[str, Any]) -> Dict[str, Any]:
        return filter_and_sort_trains(self.all_trains, filters)

    def get_phase3_benchmarks(self) -> Dict[str, Any]:
        return benchmark_algorithms(self.all_trains)

    # ===== PHASE 4: Pure Greedy Algorithm Optimization (CLO2) =====

    def get_greedy_schedules(self) -> List[TrainSchedule]:
        schedules = []
        for t in self.all_trains:
            schedules.append(TrainSchedule(
                number=t.number,
                name=t.name,
                source=t.source,
                destination=t.destination,
                arrival=t.arrival,
                departure=t.departure
            ))
        return schedules

    def run_greedy_activity_selection(self) -> Dict[str, Any]:
        schedules = self.get_greedy_schedules()
        return greedy_activity_selection(schedules)

    def run_greedy_platform_allocation(self) -> Dict[str, Any]:
        schedules = self.get_greedy_schedules()
        return greedy_platform_allocation(schedules)

    def run_greedy_cargo_knapsack(self, capacity_kg: float = 600.0) -> Dict[str, Any]:
        return greedy_fractional_knapsack(CARGO_CONSIGNMENTS, capacity_kg=capacity_kg)

    def get_phase4_greedy_analytics(self) -> Dict[str, Any]:
        schedules = self.get_greedy_schedules()
        act = greedy_activity_selection(schedules)
        plat = greedy_platform_allocation(schedules)
        cargo = greedy_fractional_knapsack(CARGO_CONSIGNMENTS, 600.0)
        return {
            "activitySelection": act,
            "platformAllocation": plat,
            "cargoKnapsack": cargo,
            "totalFleetTrains": len(schedules),
            "maxPlatformThroughput": act["totalSelected"],
            "minPlatformsNeeded": plat["minPlatformsRequired"],
            "maxRevenueEarned": cargo["totalRevenueEarned"]
        }

    # Backward compatibility helpers
    def find_route(self, start: str, end: str, criterion: str = 'distance', min_stops: int = 2) -> Dict[str, Any]:
        dijkstra_dist = dijkstra(self.graph, start, end, criterion='distance')
        dijkstra_fare = dijkstra(self.graph, start, end, criterion='fare')
        return {
            "dijkstra": dijkstra_dist,
            "dijkstraFare": dijkstra_fare,
            "dp": {"cost": 0, "path": [], "intermediateStopsCount": 0, "memoHits": 0, "memoTable": []}
        }

    def get_phase4_analytics(self) -> Dict[str, Any]:
        return self.get_phase4_greedy_analytics()

    def optimize_cargo(self, capacity_kg: int = 600) -> Dict[str, Any]:
        return self.run_greedy_cargo_knapsack(capacity_kg=float(capacity_kg))

    # ===== Utility =====

    def get_all_trains(self) -> List[Dict[str, Any]]:
        return [t.to_dict() for t in self.all_trains]
