from typing import List, Dict, Any
from .BinarySearchTree import TrainRecord

def linear_search_by_name(trains: List[TrainRecord], name: str) -> Dict[str, Any]:
    steps = 0
    lower = name.lower()
    for t in trains:
        steps += 1
        if lower in t.name.lower():
            return {"result": t, "steps": steps}
    return {"result": None, "steps": steps}

def binary_search_by_number(trains: List[TrainRecord], number: int) -> Dict[str, Any]:
    if not trains:
        return {"result": None, "steps": 0, "path": [], "sortedTrains": []}

    sorted_trains = sorted(trains, key=lambda t: t.number)
    steps = 0
    low = 0
    high = len(sorted_trains) - 1
    path = []

    while low <= high:
        steps += 1
        mid = (low + high) // 2
        mid_train = sorted_trains[mid]

        if mid_train.number == number:
            path.append({
                "step": steps, "low": low, "high": high, "mid": mid,
                "midNumber": mid_train.number, "midName": mid_train.name,
                "target": number, "comparison": "MATCH",
                "description": f"Step {steps}: Low={low}, Mid={mid} (#{mid_train.number} '{mid_train.name}'), High={high} -> MATCH found at Index [{mid}]!"
            })
            return {"result": mid_train, "steps": steps, "path": path, "sortedTrains": sorted_trains}

        if mid_train.number < number:
            path.append({
                "step": steps, "low": low, "high": high, "mid": mid,
                "midNumber": mid_train.number, "midName": mid_train.name,
                "target": number, "comparison": "GO_RIGHT",
                "description": f"Step {steps}: Low={low}, Mid={mid} (#{mid_train.number} '{mid_train.name}'), High={high} -> Mid #{mid_train.number} < Target #{number}. Target in right half."
            })
            low = mid + 1
        else:
            path.append({
                "step": steps, "low": low, "high": high, "mid": mid,
                "midNumber": mid_train.number, "midName": mid_train.name,
                "target": number, "comparison": "GO_LEFT",
                "description": f"Step {steps}: Low={low}, Mid={mid} (#{mid_train.number} '{mid_train.name}'), High={high} -> Mid #{mid_train.number} > Target #{number}. Target in left half."
            })
            high = mid - 1

    return {"result": None, "steps": steps, "path": path, "sortedTrains": sorted_trains}
