# ============================================================
# PHASE 2 — Binary Search Tree: Trains indexed by train number
# ============================================================
# WHY a BST: Train-number lookups are frequent. A BST turns
# lookup from a linear scan O(n) into O(log n) by discarding
# half the remaining data at each step.
# ============================================================

from typing import Optional, List, Dict, Any, Tuple, Callable

class TrainRecord:
    def __init__(self, number: int, name: str, source: str, destination: str, departure: str, arrival: str, base_fare: float, total_seats: int, available_seats: int, distance: float):
        self.number = number
        self.name = name
        self.source = source
        self.destination = destination
        self.departure = departure
        self.arrival = arrival
        self.base_fare = base_fare
        self.total_seats = total_seats
        self.available_seats = available_seats
        self.distance = distance

    def to_dict(self) -> Dict[str, Any]:
        return {
            "number": self.number,
            "name": self.name,
            "source": self.source,
            "destination": self.destination,
            "departure": self.departure,
            "arrival": self.arrival,
            "baseFare": self.base_fare,
            "totalSeats": self.total_seats,
            "availableSeats": self.available_seats,
            "distance": self.distance
        }

class BSTNode:
    def __init__(self, data: TrainRecord):
        self.data = data
        self.left: Optional['BSTNode'] = None
        self.right: Optional['BSTNode'] = None

class BinarySearchTree:
    def __init__(self):
        self.root: Optional[BSTNode] = None
        self._size: int = 0

    @property
    def size(self) -> int:
        return self._size

    def insert(self, data: TrainRecord) -> None:
        self.root = self._insert(self.root, data)

    def _insert(self, node: Optional[BSTNode], data: TrainRecord) -> BSTNode:
        if node is None:
            self._size += 1
            return BSTNode(data)
        if data.number < node.data.number:
            node.left = self._insert(node.left, data)
        elif data.number > node.data.number:
            node.right = self._insert(node.right, data)
        return node

    def search(self, number: int) -> Optional[TrainRecord]:
        steps = [0]
        return self._search(self.root, number, lambda n: steps.__setitem__(0, steps[0] + 1))


    def search_with_steps(self, number: int) -> Dict[str, Any]:
        steps = [0]
        path: List[int] = []

        def track(node: BSTNode):
            steps[0] += 1
            path.append(node.data.number)

        record = self._search(self.root, number, track)
        return {"record": record, "steps": steps[0], "path": path}

    def _search(self, node: Optional[BSTNode], number: int, track: Callable[[BSTNode], None]) -> Optional[TrainRecord]:
        if node is None:
            return None
        track(node)
        if number == node.data.number:
            return node.data
        if number < node.data.number:
            return self._search(node.left, number, track)
        return self._search(node.right, number, track)

    def in_order(self, node: Optional[BSTNode] = None, is_root_call: bool = True) -> List[TrainRecord]:
        if node is None and is_root_call:
            node = self.root
        result: List[TrainRecord] = []
        if node is not None:
            if node.left:
                result.extend(self.in_order(node.left, False))
            result.append(node.data)
            if node.right:
                result.extend(self.in_order(node.right, False))
        return result

    def delete(self, number: int) -> bool:
        deleted = [False]
        self.root = self._delete(self.root, number, deleted)
        if deleted[0]:
            self._size -= 1
        return deleted[0]

    def _delete(self, node: Optional[BSTNode], number: int, deleted: List[bool]) -> Optional[BSTNode]:
        if node is None:
            return None
        if number < node.data.number:
            node.left = self._delete(node.left, number, deleted)
        elif number > node.data.number:
            node.right = self._delete(node.right, number, deleted)
        else:
            deleted[0] = True
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            min_larger = self._get_min(node.right)
            node.data = min_larger.data
            dummy = [False]
            node.right = self._delete(node.right, min_larger.data.number, dummy)
        return node

    def _get_min(self, node: BSTNode) -> BSTNode:
        curr = node
        while curr.left is not None:
            curr = curr.left
        return curr

    def to_tree_dict(self, node: Optional[BSTNode] = None, is_root_call: bool = True) -> Optional[Dict[str, Any]]:
        if node is None and is_root_call:
            node = self.root
        if node is None:
            return None
        return {
            "number": node.data.number,
            "name": node.data.name,
            "source": node.data.source,
            "destination": node.data.destination,
            "left": self.to_tree_dict(node.left, False),
            "right": self.to_tree_dict(node.right, False)
        }


