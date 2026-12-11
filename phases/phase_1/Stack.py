# ============================================================
# PHASE 1 — Stack: Undo stack for booking/cancellation actions
# ============================================================
# WHY a Stack: Undo must reverse the MOST RECENT action first
# — strict LIFO order. Only a stack enforces this directly.
# ============================================================

from typing import TypeVar, Generic, Optional, List, Dict, Any

T = TypeVar('T')

class StackAction:
    def __init__(self, action_type: str, description: str, timestamp: float, passenger_id: Optional[str] = None, train_id: Optional[str] = None, seat_number: Optional[int] = None):
        self.type = action_type  # 'book' | 'cancel' | 'promote'
        self.description = description
        self.timestamp = timestamp
        self.passenger_id = passenger_id
        self.train_id = train_id
        self.seat_number = seat_number

    def to_dict(self) -> Dict[str, Any]:
        return {
            "type": self.type,
            "description": self.description,
            "timestamp": self.timestamp,
            "passengerId": self.passenger_id,
            "trainId": self.train_id,
            "seatNumber": self.seat_number
        }

class StackNode(Generic[T]):
    def __init__(self, data: T):
        self.data: T = data
        self.next: Optional['StackNode[T]'] = None

class Stack(Generic[T]):
    def __init__(self):
        self.top: Optional[StackNode[T]] = None
        self._size: int = 0

    @property
    def size(self) -> int:
        return self._size

    def push(self, data: T) -> None:
        node = StackNode(data)
        node.next = self.top
        self.top = node
        self._size += 1

    def pop(self) -> Optional[T]:
        if self.top is None:
            return None
        data = self.top.data
        self.top = self.top.next
        self._size -= 1
        return data

    def peek(self) -> Optional[T]:
        return self.top.data if self.top is not None else None

    def is_empty(self) -> bool:
        return self.top is None

    def to_list(self) -> List[T]:
        result: List[T] = []
        cur = self.top
        while cur is not None:
            result.append(cur.data)
            cur = cur.next
        return result
