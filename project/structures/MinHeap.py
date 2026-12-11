# ============================================================
# PHASE 3 — Min-Heap / Priority Queue: Priority Based Processing
# ============================================================
# WHY Min-Heap: Always yields the highest-priority item in O(1) peek
# and O(log n) pop/push operations. Perfect for priority-based passenger
# waitlist dispatching and priority train scheduling.
# ============================================================

from typing import List, Dict, Any, Optional

PRIORITY_LABELS = {
    1: "VIP / Emergency / Medical",
    2: "Senior Citizen / Divyangjan",
    3: "Defense Personnel",
    4: "Tatkal / Premium",
    5: "General Public"
}

class HeapItem:
    def __init__(self, item_id: str, name: str, priority: int, booked_at: float, category: str = None):
        self.id = item_id
        self.name = name
        self.priority = priority
        self.booked_at = booked_at
        self.category = category or PRIORITY_LABELS.get(priority, f"Priority Level {priority}")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "priority": self.priority,
            "category": self.category,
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
        copy_items = [HeapItem(x.id, x.name, x.priority, x.booked_at, x.category) for x in self.items]
        temp_heap = MinHeap()
        temp_heap.items = copy_items
        result: List[HeapItem] = []
        while temp_heap.size > 0:
            p = temp_heap.pop()
            if p:
                result.append(p)
        return result

class PriorityProcessor:
    """High-level controller for priority-based processing of requests/passengers."""
    def __init__(self):
        self.heap = MinHeap()
        self.processed_log: List[Dict[str, Any]] = []

    def enqueue(self, item_id: str, name: str, priority: int, booked_at: float) -> HeapItem:
        item = HeapItem(item_id, name, priority, booked_at)
        self.heap.push(item)
        return item

    def process_next(self) -> Optional[Dict[str, Any]]:
        item = self.heap.pop()
        if not item:
            return None
        record = {
            "processedItem": item.to_dict(),
            "remainingQueueSize": self.heap.size,
            "status": "PROCESSED"
        }
        self.processed_log.append(record)
        return record

    def process_all_priority_batch(self) -> Dict[str, Any]:
        """Processes all queued items in strict priority order, logging steps."""
        popped_order: List[Dict[str, Any]] = []
        step = 0
        while self.heap.size > 0:
            item = self.heap.pop()
            if item:
                step += 1
                popped_order.append({
                    "step": step,
                    "passenger": item.to_dict(),
                    "priorityLabel": PRIORITY_LABELS.get(item.priority, f"Level {item.priority}"),
                    "dispatchStatus": f"Dispatched #{step} (Priority {item.priority})"
                })
        return {
            "totalProcessed": len(popped_order),
            "dispatchOrder": popped_order
        }

def render_min_heap_diagram(heap: MinHeap) -> str:
    """
    Renders a text-graphic ASCII binary tree diagram of the Min-Heap priority queue.
    Visualizes root node, parent-child links, and priority levels.
    """
    lines = []
    items = heap.items
    lines.append("+------------------------------------------------------------------------+")
    lines.append("|               MIN-HEAP PRIORITY QUEUE BINARY TREE DIAGRAM              |")
    lines.append("+------------------------------------------------------------------------+")

    if not items:
        lines.append(" (Empty Heap)")
        return "\n".join(lines)

    lines.append(f"Heap Size: {len(items)} items | Root (Highest Priority): '{items[0].name}' [Priority {items[0].priority}]")
    lines.append("")

    for i, item in enumerate(items):
        depth = 0
        curr = i
        while curr > 0:
            curr = (curr - 1) // 2
            depth += 1

        indent = "    " * depth
        parent_idx = (i - 1) // 2 if i > 0 else None
        parent_str = f" [Parent: #{parent_idx} '{items[parent_idx].name}']" if parent_idx is not None else " [ROOT]"

        left_c = 2 * i + 1
        right_c = 2 * i + 2
        children = []
        if left_c < len(items):
            children.append(f"L: #{left_c} '{items[left_c].name}' (P{items[left_c].priority})")
        if right_c < len(items):
            children.append(f"R: #{right_c} '{items[right_c].name}' (P{items[right_c].priority})")
        child_str = f" -> ({', '.join(children)})" if children else " -> (Leaf)"

        prefix = "+-- " if i > 0 else "ROOT: "
        lines.append(f"{indent}{prefix}[Idx {i}] {item.name} (Priority {item.priority} - {item.category}){parent_str}{child_str}")

    lines.append("------------------------------------------------------------------------")
    return "\n".join(lines)


