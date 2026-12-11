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
from structures.Searching import linear_search_by_name, binary_search_by_number
from structures.Sorting import quick_sort, insertion_sort, sort_by_fare, sort_by_departure
from structures.Dijkstra import dijkstra
from structures.DynamicProgramming import min_cost_multi_stop
from structures.Backtracking import allocate_group_seats, GroupMember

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
        # Seed BST with trains
        for t in TRAINS:
            self.bst.insert(t)
            self.all_trains.append(t)
            self.passenger_lists[t.number] = LinkedList[Passenger]()
            self.seat_counters[t.number] = 0

        # Seed station tree
        for node in STATION_TREE:
            self.station_tree.root = self.station_tree.insert(self.station_tree.root, node)

        # Seed graph
        for from_st, to_st, dist, fare in GRAPH_EDGES:
            self.graph.add_edge(from_st, to_st, dist, fare)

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
            "steps": res["steps"]
        }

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
        binary = binary_search_by_number(sorted_by_number, by_number)
        sorted_by_fare = quick_sort(list(self.all_trains), sort_by_fare)
        sorted_by_departure = quick_sort(list(self.all_trains), sort_by_departure)

        return {
            "linear": {
                "result": linear["result"].to_dict() if linear["result"] else None,
                "steps": linear["steps"]
            },
            "binary": {
                "result": binary["result"].to_dict() if binary["result"] else None,
                "steps": binary["steps"]
            },
            "sortedByFare": [t.to_dict() for t in sorted_by_fare],
            "sortedByDeparture": [t.to_dict() for t in sorted_by_departure]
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

    # ===== PHASE 4: Route & Allocation =====

    def find_route(self, start: str, end: str) -> Dict[str, Any]:
        dijkstra_result = dijkstra(self.graph, start, end)
        dp_result = min_cost_multi_stop(self.graph, start, end)
        return {"dijkstra": dijkstra_result, "dp": dp_result}

    def allocate_group(self, group_list: List[Dict[str, str]], occupied_seats: List[int], total_seats: int) -> Dict[str, Any]:
        group = [GroupMember(m["id"], m["name"]) for m in group_list]
        occupied = set(occupied_seats)
        result = allocate_group_seats(group, occupied, total_seats)
        return {
            "backtrack": result,
            "occupiedSeats": list(occupied),
            "totalSeats": total_seats
        }

    # ===== Utility =====

    def get_all_trains(self) -> List[Dict[str, Any]]:
        return [t.to_dict() for t in self.all_trains]
