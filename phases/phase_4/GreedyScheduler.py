# ============================================================
# PHASE 4: GREEDY ALGORITHMIC PROBLEM SOLVING (CLO2)
# Real-World Railway Optimization Algorithms:
# 1. Greedy Activity Selection (Single-Platform Schedule Optimization)
# 2. Greedy Interval Partitioning (Minimum Platforms Allocation)
# 3. Greedy Fractional Knapsack (Parcel Van Cargo Yield Maximization)
# ============================================================

import os
import sys
from typing import List, Dict, Any, Tuple, Optional

def time_to_minutes(time_str: str) -> int:
    """Converts 'HH:MM' 24-hour string to integer minutes since midnight."""
    parts = str(time_str).strip().split(":")
    hours = int(parts[0])
    minutes = int(parts[1]) if len(parts) > 1 else 0
    return hours * 60 + minutes

def minutes_to_time(minutes: int) -> str:
    """Converts integer minutes since midnight back to 'HH:MM' string."""
    m = minutes % 1440
    hours = m // 60
    mins = m % 60
    return f"{hours:02d}:{mins:02d}"

class TrainSchedule:
    def __init__(
        self,
        number: int,
        name: str,
        source: str,
        destination: str,
        arrival: str,
        departure: str,
        priority: int = 1
    ):
        self.number = int(number)
        self.name = str(name)
        self.source = str(source)
        self.destination = str(destination)
        self.arrival = str(arrival)
        self.departure = str(departure)
        self.priority = int(priority)

        self.arr_min = time_to_minutes(self.arrival)
        self.dep_min = time_to_minutes(self.departure)
        
        # If departure is earlier than arrival, it crosses midnight into the next day
        if self.dep_min <= self.arr_min:
            self.dep_min += 1440

        self.duration_min = self.dep_min - self.arr_min
        self.platform: Optional[int] = None

    def to_dict(self) -> Dict[str, Any]:
        return {
            "number": self.number,
            "name": self.name,
            "source": self.source,
            "destination": self.destination,
            "arrival": self.arrival,
            "departure": self.departure,
            "arrivalMinutes": self.arr_min,
            "departureMinutes": self.dep_min,
            "durationMinutes": self.duration_min,
            "platform": self.platform,
            "priority": self.priority
        }


# ============================================================
# 1. GREEDY ACTIVITY SELECTION PROBLEM (CLRS Chapter 16.1)
# Optimizing Single Track / Platform Capacity
# ============================================================
def greedy_activity_selection(trains: List[TrainSchedule]) -> Dict[str, Any]:
    """
    Classic Greedy Activity Selection Algorithm.
    Maximizes the number of non-overlapping trains scheduled on a single platform/track.
    
    Greedy Choice Property:
    Always select the train with the earliest finishing (departure) time.
    This leaves the maximal remaining time on the platform for subsequent trains.
    
    Time Complexity: O(N log N) for sorting + O(N) single-pass greedy scan.
    Space Complexity: O(N) to store schedule output.
    """
    if not trains:
        return {
            "selectedTrains": [],
            "rejectedTrains": [],
            "totalSelected": 0,
            "totalCandidates": 0,
            "steps": [],
            "utilizationPercent": 0.0
        }

    # Step 1: Sort trains in ascending order of departure (finish) time
    sorted_trains = sorted(trains, key=lambda t: (t.dep_min, t.arr_min))

    selected: List[TrainSchedule] = []
    rejected: List[Dict[str, Any]] = []
    steps: List[Dict[str, Any]] = []

    steps.append({
        "stepNumber": 1,
        "type": "SORT",
        "description": f"Sorted {len(trains)} trains in ascending order of departure (finish) time."
    })

    # Step 2: Greedily select the first train with the earliest departure time
    first_train = sorted_trains[0]
    first_train.platform = 1
    selected.append(first_train)
    last_finish_time = first_train.dep_min

    steps.append({
        "stepNumber": 2,
        "type": "GREEDY_CHOICE",
        "train": first_train.name,
        "number": first_train.number,
        "interval": f"{first_train.arrival} -> {first_train.departure}",
        "description": f"Greedily selected first train #{first_train.number} ({first_train.name}) with earliest finish time {first_train.departure}."
    })

    step_counter = 3

    # Step 3: Iterate through remaining trains and greedily pick the next compatible train
    for t in sorted_trains[1:]:
        if t.arr_min >= last_finish_time:
            # Compatible (No overlap with last scheduled train)
            t.platform = 1
            selected.append(t)
            steps.append({
                "stepNumber": step_counter,
                "type": "SELECT",
                "train": t.name,
                "number": t.number,
                "interval": f"{t.arrival} -> {t.departure}",
                "description": f"Selected train #{t.number} ({t.name}): Arrival {t.arrival} >= Previous departure {minutes_to_time(last_finish_time)}. No collision."
            })
            last_finish_time = t.dep_min
        else:
            # Conflict / Overlap -> Reject
            conflict_overlap = last_finish_time - t.arr_min
            rejected.append({
                "train": t.to_dict(),
                "reason": f"Platform conflict with earlier train: overlaps by {conflict_overlap} minutes."
            })
            steps.append({
                "stepNumber": step_counter,
                "type": "REJECT",
                "train": t.name,
                "number": t.number,
                "interval": f"{t.arrival} -> {t.departure}",
                "description": f"Rejected train #{t.number} ({t.name}): Arrival {t.arrival} < Previous departure {minutes_to_time(last_finish_time)} (Overlap: {conflict_overlap} min)."
            })
        step_counter += 1

    total_track_time_min = sum(t.duration_min for t in selected)
    utilization_pct = round((total_track_time_min / 1440.0) * 100, 1)

    return {
        "selectedTrains": [t.to_dict() for t in selected],
        "rejectedTrains": rejected,
        "totalSelected": len(selected),
        "totalCandidates": len(trains),
        "totalTrackTimeMinutes": total_track_time_min,
        "utilizationPercent": utilization_pct,
        "steps": steps
    }


# ============================================================
# 2. GREEDY INTERVAL PARTITIONING (MINIMUM PLATFORMS REQUIRED)
# Complete Station Dispatch & Conflict-Free Platform Assignment
# ============================================================
def greedy_platform_allocation(trains: List[TrainSchedule]) -> Dict[str, Any]:
    """
    Greedy Interval Partitioning Algorithm.
    Finds the absolute minimum number of railway station platforms needed
    so that every train is accommodated with ZERO delay and ZERO track collisions.
    
    Greedy Strategy:
    1. Sort all trains by arrival time.
    2. Maintain an array of platforms tracking the departure time of their current train.
    3. For each arriving train, greedily assign it to the first platform whose current train has departed.
    4. If no platform is free, greedily spawn a new platform.
    
    Time Complexity: O(N log N)
    Space Complexity: O(N)
    """
    if not trains:
        return {
            "minPlatformsRequired": 0,
            "platformAssignments": {},
            "timelineSteps": [],
            "maxConcurrentTrains": 0
        }

    # Sort trains strictly by arrival time
    sorted_by_arrival = sorted(trains, key=lambda t: (t.arr_min, t.dep_min))

    # platforms list stores the departure time (in minutes) of the last assigned train
    platform_free_at: List[int] = []
    platform_trains: Dict[int, List[Dict[str, Any]]] = {}
    timeline_steps: List[Dict[str, Any]] = []

    step_counter = 1

    for t in sorted_by_arrival:
        assigned_platform = -1

        # Greedily search for an existing platform that is already free
        for p_idx, free_time in enumerate(platform_free_at):
            if t.arr_min >= free_time:
                assigned_platform = p_idx + 1
                platform_free_at[p_idx] = t.dep_min
                break

        if assigned_platform != -1:
            # Reused an existing free platform
            t.platform = assigned_platform
            if assigned_platform not in platform_trains:
                platform_trains[assigned_platform] = []
            platform_trains[assigned_platform].append(t.to_dict())

            timeline_steps.append({
                "stepNumber": step_counter,
                "type": "REUSE_PLATFORM",
                "trainNumber": t.number,
                "trainName": t.name,
                "platform": assigned_platform,
                "arrival": t.arrival,
                "departure": t.departure,
                "description": f"Train #{t.number} ({t.name}) arrived at {t.arrival}: Assigned to existing Platform {assigned_platform} (Free since {minutes_to_time(free_time)})."
            })
        else:
            # All existing platforms are currently occupied -> Greedily spawn new platform
            new_platform = len(platform_free_at) + 1
            t.platform = new_platform
            platform_free_at.append(t.dep_min)
            platform_trains[new_platform] = [t.to_dict()]

            timeline_steps.append({
                "stepNumber": step_counter,
                "type": "NEW_PLATFORM",
                "trainNumber": t.number,
                "trainName": t.name,
                "platform": new_platform,
                "arrival": t.arrival,
                "departure": t.departure,
                "description": f"Train #{t.number} ({t.name}) arrived at {t.arrival}: All platforms busy! Greedily opened Platform {new_platform}."
            })

        step_counter += 1

    return {
        "minPlatformsRequired": len(platform_free_at),
        "totalTrainsHandled": len(trains),
        "platformAssignments": platform_trains,
        "timelineSteps": timeline_steps,
        "maxConcurrentTrains": len(platform_free_at)
    }


# ============================================================
# 3. GREEDY FRACTIONAL KNAPSACK (CARGO REVENUE MAXIMIZATION)
# ============================================================
def greedy_fractional_knapsack(items: List[Dict[str, Any]], capacity_kg: float = 600.0) -> Dict[str, Any]:
    """
    Classic Greedy Fractional Knapsack Algorithm (CLRS Chapter 16.2).
    Maximizes parcel cargo revenue yield under payload weight limits.
    
    Greedy Choice Property:
    Sort items by value-to-weight ratio (INR/kg) in descending order.
    Greedily take full package if it fits, or fractional portion to saturate payload.
    
    Time Complexity: O(N log N)
    Space Complexity: O(N)
    """
    augmented = []
    for item in items:
        w = float(item["weight"])
        v = float(item["value"])
        ratio = v / w if w > 0 else 0.0
        augmented.append({
            "id": item["id"],
            "name": item["name"],
            "category": item.get("category", "General"),
            "weight": w,
            "value": v,
            "ratio": round(ratio, 2)
        })

    # Sort descending by ratio
    augmented.sort(key=lambda x: x["ratio"], reverse=True)

    rem_cap = float(capacity_kg)
    total_val = 0.0
    total_wt = 0.0
    taken_items = []
    steps = []

    step_num = 1
    for it in augmented:
        if rem_cap <= 0:
            break

        if it["weight"] <= rem_cap:
            # Take full
            fraction = 1.0
            weight_taken = it["weight"]
            val_taken = it["value"]
            rem_cap -= weight_taken
            total_val += val_taken
            total_wt += weight_taken

            taken_items.append({
                **it,
                "fraction": 1.0,
                "weightTaken": weight_taken,
                "revenueEarned": val_taken,
                "status": "FULL"
            })
            steps.append({
                "stepNumber": step_num,
                "type": "TAKE_FULL",
                "item": it["name"],
                "ratio": it["ratio"],
                "weight": weight_taken,
                "revenue": val_taken,
                "description": f"Greedily packed 100% of {it['name']} ({weight_taken} kg at Rs.{it['ratio']}/kg) -> +Rs.{val_taken:,.0f}."
            })
        else:
            # Take fraction
            fraction = round(rem_cap / it["weight"], 3)
            weight_taken = rem_cap
            val_taken = round(it["value"] * fraction, 2)
            rem_cap = 0.0
            total_val += val_taken
            total_wt += weight_taken

            taken_items.append({
                **it,
                "fraction": fraction,
                "weightTaken": weight_taken,
                "revenueEarned": val_taken,
                "status": f"FRACTION ({int(fraction*100)}%)"
            })
            steps.append({
                "stepNumber": step_num,
                "type": "TAKE_FRACTION",
                "item": it["name"],
                "ratio": it["ratio"],
                "weight": weight_taken,
                "revenue": val_taken,
                "description": f"Payload saturated! Greedily packed {int(fraction*100)}% of {it['name']} ({weight_taken:.1f} kg at Rs.{it['ratio']}/kg) -> +Rs.{val_taken:,.0f}."
            })
            break
        step_num += 1

    return {
        "capacityKg": capacity_kg,
        "totalWeightKg": round(total_wt, 1),
        "totalRevenueEarned": round(total_val, 2),
        "utilizationPercent": round((total_wt / capacity_kg) * 100, 1),
        "selectedCount": len(taken_items),
        "selectedItems": taken_items,
        "steps": steps
    }
