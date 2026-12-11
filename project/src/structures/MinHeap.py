from typing import List, Dict, Any, Optional

class HeapItem:
    def __init__(self, item_id: str, name: str, priority: int, booked_at: float):
        self.id = item_id
        self.name = name
        self.priority = priority
        self.booked_at = booked_at

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "priority": self.priority,
            "bookedAt": self.booked_at
        }

class MinHeap:
    def __init__(self):
        self.items: List[HeapItem] = []

    @property
    def size(self) -> int:
        return len(self.items)

    def parent(self, i: int) -> int:
        return (i - 1) // 2

    def left_child(self, i: int) -> int:
        return 2 * i + 1

    def right_child(self, i: int) -> int:
        return 2 * i + 2

    def swap(self, i: int, j: int) -> None:
        self.items[i], self.items[j] = self.items[j], self.items[i]

    def push(self, item: HeapItem) -> None:
        self.items.append(item)
        self.heapify_up(len(self.items) - 1)

    def heapify_up(self, i: int) -> None:
        while i > 0 and self.items[i].priority < self.items[self.parent(i)].priority:
            self.swap(i, self.parent(i))
            i = self.parent(i)

    def pop(self) -> Optional[HeapItem]:
        if len(self.items) == 0:
            return None
        min_item = self.items[0]
        last = self.items.pop()
        if len(self.items) > 0:
            self.items[0] = last
            self.heapify_down(0)
        return min_item

    def heapify_down(self, i: int) -> None:
        smallest = i
        left = self.left_child(i)
        right = self.right_child(i)

        if left < len(self.items) and self.items[left].priority < self.items[smallest].priority:
            smallest = left
        if right < len(self.items) and self.items[right].priority < self.items[smallest].priority:
            smallest = right

        if smallest != i:
            self.swap(i, smallest)
            self.heapify_down(smallest)

    def peek(self) -> Optional[HeapItem]:
        return self.items[0] if len(self.items) > 0 else None

    def to_sorted_array(self) -> List[HeapItem]:
        copy_items = [HeapItem(x.id, x.name, x.priority, x.booked_at) for x in self.items]
        temp_heap = MinHeap()
        temp_heap.items = copy_items
        result: List[HeapItem] = []
        while temp_heap.size > 0:
            p = temp_heap.pop()
            if p:
                result.append(p)
        return result
