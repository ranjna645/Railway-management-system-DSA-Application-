# ============================================================
# PHASE 1 — Queue: FIFO waitlist for booking requests
# ============================================================
# WHY a Queue: Waitlisted passengers must be served in the
# order they requested, for fairness. A queue guarantees FIFO.
# ============================================================

from typing import TypeVar, Generic, Optional, List

T = TypeVar('T')

class QNode(Generic[T]):
    def __init__(self, data: T):
        self.data: T = data
        self.next: Optional['QNode[T]'] = None

class Queue(Generic[T]):
    def __init__(self):
        self.front: Optional[QNode[T]] = None
        self.rear: Optional[QNode[T]] = None
        self._size: int = 0

    @property
    def size(self) -> int:
        return self._size

    def enqueue(self, data: T) -> None:
        node = QNode(data)
        if self.rear is None:
            self.front = node
            self.rear = node
        else:
            self.rear.next = node
            self.rear = node
        self._size += 1

    def dequeue(self) -> Optional[T]:
        if self.front is None:
            return None
        data = self.front.data
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        self._size -= 1
        return data

    def peek(self) -> Optional[T]:
        return self.front.data if self.front is not None else None

    def is_empty(self) -> bool:
        return self.front is None

    def to_list(self) -> List[T]:
        result: List[T] = []
        cur = self.front
        while cur is not None:
            result.append(cur.data)
            cur = cur.next
        return result
