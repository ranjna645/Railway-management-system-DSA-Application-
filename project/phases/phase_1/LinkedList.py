# ============================================================
# PHASE 1 — LinkedList: Passenger manifest per train
# ============================================================
# WHY a Linked List: Bookings and cancellations happen
# constantly throughout the day. A linked list gives O(1)
# insert/delete at a known position without shifting the rest
# of the list, which an array would force us to do.
# ============================================================

from typing import TypeVar, Generic, Optional, Callable, List, Dict, Any

T = TypeVar('T')

class Passenger:
    def __init__(self, id: str, name: str, age: int, seat_number: int, status: str, priority: int, booked_at: float):
        self.id = id
        self.name = name
        self.age = age
        self.seat_number = seat_number
        self.status = status  # 'confirmed' | 'waitlisted'
        self.priority = priority
        self.booked_at = booked_at

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "age": self.age,
            "seatNumber": self.seat_number,
            "status": self.status,
            "priority": self.priority,
            "bookedAt": self.booked_at
        }

class LLNode(Generic[T]):
    def __init__(self, data: T):
        self.data: T = data
        self.next: Optional['LLNode[T]'] = None

class LinkedList(Generic[T]):
    def __init__(self):
        self.head: Optional[LLNode[T]] = None
        self._size: int = 0

    @property
    def size(self) -> int:
        return self._size

    def insert(self, data: T) -> None:
        node = LLNode(data)
        if self.head is None:
            self.head = node
        else:
            cur = self.head
            while cur.next is not None:
                cur = cur.next
            cur.next = node
        self._size += 1

    def delete(self, predicate: Callable[[T], bool]) -> Optional[T]:
        if self.head is None:
            return None

        if predicate(self.head.data):
            removed = self.head.data
            self.head = self.head.next
            self._size -= 1
            return removed

        cur = self.head
        while cur.next is not None:
            if predicate(cur.next.data):
                removed = cur.next.data
                cur.next = cur.next.next
                self._size -= 1
                return removed
            cur = cur.next
        return None

    def traverse(self) -> List[T]:
        result: List[T] = []
        cur = self.head
        while cur is not None:
            result.append(cur.data)
            cur = cur.next
        return result

    def find(self, predicate: Callable[[T], bool]) -> Optional[T]:
        cur = self.head
        while cur is not None:
            if predicate(cur.data):
                return cur.data
            cur = cur.next
        return None

    def update(self, predicate: Callable[[T], bool], updater: Callable[[T], T]) -> bool:
        cur = self.head
        while cur is not None:
            if predicate(cur.data):
                cur.data = updater(cur.data)
                return True
            cur = cur.next
        return False
