# ============================================================
# PHASE 3 — Linear Search & Binary Search (Number & Name)
# ============================================================
# WHY Linear Search: Unsorted data scans item-by-item, baseline.
# WHY Binary Search by Train Number: O(log n) efficiency on data sorted by number.
# WHY Binary Search by Train Name: O(log n) search on pre-sorted train names
# (alphabetical ordering), discarding half the array at each decision step.
# ============================================================

import os
import sys
from typing import List, Dict, Any, Optional

_curr_dir = os.path.dirname(os.path.abspath(__file__))
_parent_dir = os.path.dirname(_curr_dir)
for p in (_curr_dir, _parent_dir):
    if p not in sys.path:
        sys.path.insert(0, p)

try:
    from .BinarySearchTree import TrainRecord
except (ImportError, ValueError):
    try:
        from phase_2.BinarySearchTree import TrainRecord
    except ImportError:
        from BinarySearchTree import TrainRecord

def linear_search_by_name(trains: List[TrainRecord], name: str) -> Dict[str, Any]:
    steps = 0
    lower = name.strip().lower()
    path: List[Dict[str, Any]] = []

    for idx, t in enumerate(trains):
        steps += 1
        is_match = lower in t.name.lower()
        path.append({
            "step": steps,
            "index": idx,
            "trainNumber": t.number,
            "trainName": t.name,
            "matched": is_match
        })
        if is_match:
            return {"result": t, "steps": steps, "path": path}

    return {"result": None, "steps": steps, "path": path}

def binary_search_by_number(trains: List[TrainRecord], number: int) -> Dict[str, Any]:
    """
    Performs Binary Search by Train Number.
    First sorts the trains array in ascending order by train number, then executes binary search
    comparing integer train numbers with full step-by-step trace and pointer tracking.
    """
    if not trains:
        return {"result": None, "steps": 0, "path": [], "sortedTrains": []}

    # Sort trains in ascending order by train number
    sorted_trains = sorted(trains, key=lambda t: t.number)

    steps = 0
    low = 0
    high = len(sorted_trains) - 1
    path: List[Dict[str, Any]] = []

    while low <= high:
        steps += 1
        mid = (low + high) // 2
        mid_train = sorted_trains[mid]

        if mid_train.number == number:
            path.append({
                "step": steps,
                "low": low,
                "high": high,
                "mid": mid,
                "midNumber": mid_train.number,
                "midName": mid_train.name,
                "target": number,
                "comparison": "MATCH",
                "description": f"Step {steps}: Low={low}, Mid={mid} (#{mid_train.number} '{mid_train.name}'), High={high} -> MATCH found at Index [{mid}]!"
            })
            return {"result": mid_train, "steps": steps, "path": path, "sortedTrains": sorted_trains}

        if mid_train.number < number:
            comparison = "GO_RIGHT"
            path.append({
                "step": steps,
                "low": low,
                "high": high,
                "mid": mid,
                "midNumber": mid_train.number,
                "midName": mid_train.name,
                "target": number,
                "comparison": comparison,
                "description": f"Step {steps}: Low={low}, Mid={mid} (#{mid_train.number} '{mid_train.name}'), High={high} -> Mid #{mid_train.number} < Target #{number}. Target in right half."
            })
            low = mid + 1
        else:
            comparison = "GO_LEFT"
            path.append({
                "step": steps,
                "low": low,
                "high": high,
                "mid": mid,
                "midNumber": mid_train.number,
                "midName": mid_train.name,
                "target": number,
                "comparison": comparison,
                "description": f"Step {steps}: Low={low}, Mid={mid} (#{mid_train.number} '{mid_train.name}'), High={high} -> Mid #{mid_train.number} > Target #{number}. Target in left half."
            })
            high = mid - 1

    return {"result": None, "steps": steps, "path": path, "sortedTrains": sorted_trains}

def binary_search_by_name(trains: List[TrainRecord], target_name: str) -> Dict[str, Any]:
    """
    Performs Binary Search by Train Name.
    First sorts the trains array alphabetically by name, then executes binary search
    comparing string names case-insensitively with full step-by-step trace.
    """
    target_clean = target_name.strip().lower()
    if not target_clean:
        return {"result": None, "steps": 0, "path": [], "sortedTrains": []}

    # Sort trains alphabetically by name for binary search
    sorted_trains = sorted(trains, key=lambda t: t.name.lower())

    steps = 0
    low = 0
    high = len(sorted_trains) - 1
    path: List[Dict[str, Any]] = []

    while low <= high:
        steps += 1
        mid = (low + high) // 2
        mid_train = sorted_trains[mid]
        mid_name_clean = mid_train.name.lower()

        # Check exact or substring match
        if target_clean in mid_name_clean or mid_name_clean.startswith(target_clean):
            path.append({
                "step": steps,
                "low": low,
                "high": high,
                "mid": mid,
                "midName": mid_train.name,
                "midNumber": mid_train.number,
                "target": target_name,
                "comparison": "MATCH",
                "description": f"Step {steps}: Low={low}, Mid={mid} ('{mid_train.name}'), High={high} -> MATCH found!"
            })
            return {"result": mid_train, "steps": steps, "path": path, "sortedTrains": sorted_trains}

        if mid_name_clean < target_clean:
            comparison = "GO_RIGHT"
            path.append({
                "step": steps,
                "low": low,
                "high": high,
                "mid": mid,
                "midName": mid_train.name,
                "midNumber": mid_train.number,
                "target": target_name,
                "comparison": comparison,
                "description": f"Step {steps}: Low={low}, Mid={mid} ('{mid_train.name}'), High={high} -> '{mid_train.name}' < '{target_name}'. Target in right half."
            })
            low = mid + 1
        else:
            comparison = "GO_LEFT"
            path.append({
                "step": steps,
                "low": low,
                "high": high,
                "mid": mid,
                "midName": mid_train.name,
                "midNumber": mid_train.number,
                "target": target_name,
                "comparison": comparison,
                "description": f"Step {steps}: Low={low}, Mid={mid} ('{mid_train.name}'), High={high} -> '{mid_train.name}' > '{target_name}'. Target in left half."
            })
            high = mid - 1

    return {"result": None, "steps": steps, "path": path, "sortedTrains": sorted_trains}

def render_binary_search_diagram(search_res: Dict[str, Any]) -> str:
    """
    Renders an ASCII diagrammatic representation of Binary Search execution steps.
    Shows LOW, MID, HIGH pointers, active search bounds, and discarded half elements at each step.
    """
    lines = []
    sorted_trains = search_res.get("sortedTrains", [])
    path = search_res.get("path", [])

    lines.append("+------------------------------------------------------------------------+")
    lines.append("|              BINARY SEARCH POINTER DIAGRAMMATIC TRACE                  |")
    lines.append("+------------------------------------------------------------------------+")

    if not sorted_trains or not path:
        lines.append("No binary search steps recorded.")
        return "\n".join(lines)

    for step_info in path:
        step = step_info.get("step", 0)
        low = step_info.get("low", 0)
        mid = step_info.get("mid", 0)
        high = step_info.get("high", 0)
        target = step_info.get("target", "")
        comparison = step_info.get("comparison", "")

        lines.append(f"\n--- STEP {step} (Target: '{target}', Comparison: {comparison}) ---")

        # Build pointer & value rows
        indices_row = "Indices:  "
        values_row =  "Values:   "
        pointer_row = "Pointers: "

        for i, t in enumerate(sorted_trains):
            val = str(t.number) if hasattr(t, 'number') else str(t.get('number', ''))
            key_display = val if val else (t.name if hasattr(t, 'name') else t.get('name', ''))[:8]

            p_str = ""
            if i == low and i == mid and i == high:
                p_str = "[L/M/H]"
            elif i == low and i == mid:
                p_str = "[L/M]"
            elif i == mid and i == high:
                p_str = "[M/H]"
            elif i == low:
                p_str = "[LOW]"
            elif i == mid:
                p_str = "[MID]"
            elif i == high:
                p_str = "[HIGH]"
            else:
                p_str = " | "

            if i < low or i > high:
                val_display = f"x({key_display})x"
            else:
                val_display = f"[{key_display}]"

            indices_row += f"  [{i}]  "
            values_row  += f"{val_display:^9}"
            pointer_row += f"{p_str:^9}"

        lines.append(indices_row)
        lines.append(values_row)
        lines.append(pointer_row)
        lines.append(f"  ==> {step_info.get('description', '')}")

    lines.append("\n------------------------------------------------------------------------")
    return "\n".join(lines)


