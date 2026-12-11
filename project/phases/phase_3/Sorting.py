# ============================================================
# PHASE 3 — Sorting: Merge Sort, Quick Sort & Insertion Sort
# ============================================================
# WHY Merge Sort: Guaranteed O(n log n) time complexity in all cases
# (best, average, worst). Stable sorting preserves order of equal items.
# Ideal for sorting train records by train number with step-by-step trace.
# WHY Quick Sort: Fast O(n log n) average case sorting for dynamic lists.
# WHY Insertion Sort: Low overhead O(n) for nearly-sorted small waitlists.
# ============================================================

from typing import List, TypeVar, Callable, Dict, Any
try:
    from .BinarySearchTree import TrainRecord
except ImportError:
    try:
        from ..phase_2.BinarySearchTree import TrainRecord
    except ImportError:
        from phase_2.BinarySearchTree import TrainRecord

T = TypeVar('T')

def merge_sort(arr: List[T], compare: Callable[[T, T], int]) -> List[T]:
    """Standard recursive Merge Sort algorithm."""
    if len(arr) <= 1:
        return list(arr)

    mid = len(arr) // 2
    left_sorted = merge_sort(arr[:mid], compare)
    right_sorted = merge_sort(arr[mid:], compare)

    return _merge(left_sorted, right_sorted, compare)

def _merge(left: List[T], right: List[T], compare: Callable[[T, T], int]) -> List[T]:
    merged: List[T] = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if compare(left[i], right[j]) <= 0:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged

def merge_sort_with_steps(arr: List[TrainRecord], key_fn: Callable[[TrainRecord], Any] = None) -> Dict[str, Any]:
    """
    Performs Merge Sort on train records while recording every step of the
    divide-and-conquer process (divide/split steps and conquer/merge steps).
    """
    if key_fn is None:
        key_fn = lambda t: t.number

    steps: List[Dict[str, Any]] = []
    step_counter = [0]

    def _sort(sub_arr: List[TrainRecord], depth: int) -> List[TrainRecord]:
        if len(sub_arr) <= 1:
            return list(sub_arr)

        mid = len(sub_arr) // 2
        left_part = sub_arr[:mid]
        right_part = sub_arr[mid:]

        step_counter[0] += 1
        steps.append({
            "step": step_counter[0],
            "type": "DIVIDE",
            "depth": depth,
            "description": f"Dividing {len(sub_arr)} trains into Left ({len(left_part)}) and Right ({len(right_part)}) subarrays",
            "input": [t.to_dict() if hasattr(t, 'to_dict') else {"number": t.number, "name": t.name} for t in sub_arr],
            "left": [t.to_dict() if hasattr(t, 'to_dict') else {"number": t.number, "name": t.name} for t in left_part],
            "right": [t.to_dict() if hasattr(t, 'to_dict') else {"number": t.number, "name": t.name} for t in right_part]
        })

        left_sorted = _sort(left_part, depth + 1)
        right_sorted = _sort(right_part, depth + 1)

        merged: List[TrainRecord] = []
        i = 0
        j = 0
        while i < len(left_sorted) and j < len(right_sorted):
            if key_fn(left_sorted[i]) <= key_fn(right_sorted[j]):
                merged.append(left_sorted[i])
                i += 1
            else:
                merged.append(right_sorted[j])
                j += 1
        merged.extend(left_sorted[i:])
        merged.extend(right_sorted[j:])

        step_counter[0] += 1
        steps.append({
            "step": step_counter[0],
            "type": "MERGE",
            "depth": depth,
            "description": f"Merging sorted Left ({len(left_sorted)}) and Right ({len(right_sorted)}) -> {len(merged)} trains sorted by train number",
            "left": [t.to_dict() if hasattr(t, 'to_dict') else {"number": t.number, "name": t.name} for t in left_sorted],
            "right": [t.to_dict() if hasattr(t, 'to_dict') else {"number": t.number, "name": t.name} for t in right_sorted],
            "result": [t.to_dict() if hasattr(t, 'to_dict') else {"number": t.number, "name": t.name} for t in merged]
        })

        return merged

    sorted_result = _sort(arr, 0)
    return {
        "sortedTrains": sorted_result,
        "steps": steps,
        "totalSteps": len(steps)
    }

def quick_sort(arr: List[T], compare: Callable[[T, T], int]) -> List[T]:
    if len(arr) <= 1:
        return list(arr)

    pivot = arr[len(arr) // 2]
    left: List[T] = []
    right: List[T] = []
    equal: List[T] = []

    for item in arr:
        c = compare(item, pivot)
        if c < 0:
            left.append(item)
        elif c > 0:
            right.append(item)
        else:
            equal.append(item)

    return quick_sort(left, compare) + equal + quick_sort(right, compare)

def insertion_sort(arr: List[T], compare: Callable[[T, T], int]) -> List[T]:
    result = list(arr)
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and compare(result[j], key) > 0:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    return result

def sort_by_number(a: TrainRecord, b: TrainRecord) -> int:
    if a.number < b.number:
        return -1
    elif a.number > b.number:
        return 1
    return 0

def sort_by_name(a: TrainRecord, b: TrainRecord) -> int:
    a_name = a.name.lower()
    b_name = b.name.lower()
    if a_name < b_name:
        return -1
    elif a_name > b_name:
        return 1
    return 0

def sort_by_fare(a: TrainRecord, b: TrainRecord) -> int:
    if a.base_fare < b.base_fare:
        return -1
    elif a.base_fare > b.base_fare:
        return 1
    return 0

def sort_by_departure(a: TrainRecord, b: TrainRecord) -> int:
    if a.departure < b.departure:
        return -1
    elif a.departure > b.departure:
        return 1
    return 0

def sort_by_distance(a: TrainRecord, b: TrainRecord) -> int:
    if a.distance < b.distance:
        return -1
    elif a.distance > b.distance:
        return 1
    return 0

def render_merge_sort_diagram(merge_res: Dict[str, Any]) -> str:
    """
    Renders a text-graphic ASCII diagram of the Merge Sort divide-and-conquer execution tree.
    Shows the step-by-step splitting of arrays into left/right halves and merging back up into a sorted array.
    """
    lines = []
    lines.append("+------------------------------------------------------------------------+")
    lines.append("|              MERGE SORT DIVIDE-AND-CONQUER DIAGRAM                     |")
    lines.append("+------------------------------------------------------------------------+")

    steps = merge_res.get("steps", [])
    divide_steps = [s for s in steps if s.get("type") == "DIVIDE"]
    merge_steps = [s for s in steps if s.get("type") == "MERGE"]

    lines.append("\n[1. DIVIDE PHASE -- Array Splitting Hierarchy Tree]")
    for s in divide_steps:
        depth = s.get("depth", 0)
        indent = "    " * depth
        left_nums = [t.get("number") if isinstance(t, dict) else t.number for t in s.get("left", [])]
        right_nums = [t.get("number") if isinstance(t, dict) else t.number for t in s.get("right", [])]
        lines.append(f"{indent}+-- [Depth {depth} - Step {s.get('step')}] DIVIDE")
        lines.append(f"{indent}|   +-- Left Subarray : {left_nums}")
        lines.append(f"{indent}|   +-- Right Subarray: {right_nums}")

    lines.append("\n[2. CONQUER & MERGE PHASE -- Sorted Array Reconstruction]")
    for s in merge_steps:
        depth = s.get("depth", 0)
        indent = "    " * depth
        left_nums = [t.get("number") if isinstance(t, dict) else t.number for t in s.get("left", [])]
        right_nums = [t.get("number") if isinstance(t, dict) else t.number for t in s.get("right", [])]
        res_nums = [t.get("number") if isinstance(t, dict) else t.number for t in s.get("result", [])]
        lines.append(f"{indent}+-- [Depth {depth} - Step {s.get('step')}] MERGE")
        lines.append(f"{indent}|   +-- Merging {left_nums} + {right_nums}")
        lines.append(f"{indent}|   +-- Result -> {res_nums}")

    sorted_trains = merge_res.get("sortedTrains", [])
    sorted_nums = [t.number if hasattr(t, 'number') else t.get("number") for t in sorted_trains]
    lines.append("\n[FINAL SORTED TRAINS ARRAY]")
    lines.append(f"  ==> {sorted_nums}")
    lines.append("------------------------------------------------------------------------")
    diagram_str = "\n".join(lines)
    return diagram_str


