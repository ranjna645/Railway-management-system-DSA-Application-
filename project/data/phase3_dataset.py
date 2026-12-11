# ============================================================
# PHASE 3 DATASET: Searching, Merge Sorting & Priority Queue (8 Trains Edition)
# ============================================================
# Contains official 8-train fleet records, multi-tier waitlist,
# and benchmarking structures for Phase 3 DSA validation.
# ============================================================

import os
import sys
import json
from typing import List, Dict, Any, Optional

# Safe relative and workspace imports for TrainRecord and HeapItem
try:
    from structures.BinarySearchTree import TrainRecord
except ImportError:
    try:
        from ..structures.BinarySearchTree import TrainRecord
    except ImportError:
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

try:
    from structures.MinHeap import HeapItem
except ImportError:
    try:
        from ..structures.MinHeap import HeapItem
    except ImportError:
        class HeapItem:
            def __init__(self, item_id: str, name: str, priority: int, booked_at: float, category: str = None):
                self.id = item_id
                self.name = name
                self.priority = priority
                self.booked_at = booked_at
                self.category = category or f"Priority Level {priority}"

            def to_dict(self) -> Dict[str, Any]:
                return {
                    "id": self.id,
                    "name": self.name,
                    "priority": self.priority,
                    "category": self.category,
                    "bookedAt": self.booked_at
                }

# --- 1. The Official 8 Train Fleet ---
PHASE3_TRAINS: List[TrainRecord] = [
    TrainRecord(12001, "Shatabdi Express", "New Delhi", "Bhopal", "06:00", "14:00", 1250.0, 50, 42, 705.0),
    TrainRecord(12007, "Gatimaan Express", "Hazrat Nizamuddin", "Agra Cantt", "08:10", "09:50", 750.0, 40, 35, 188.0),
    TrainRecord(12259, "Garib Rath Express", "Sealdah", "New Delhi", "20:00", "12:30", 850.0, 60, 15, 1450.0),
    TrainRecord(12424, "Vande Bharat Express", "New Delhi", "Varanasi", "06:00", "14:00", 1750.0, 45, 0, 757.0),
    TrainRecord(12431, "Rajdhani Express", "Thiruvananthapuram", "Hazrat Nizamuddin", "19:15", "12:35", 3400.0, 60, 50, 2848.0),
    TrainRecord(12608, "Brindavan Express", "Chennai", "Bengaluru", "07:15", "13:00", 550.0, 48, 10, 360.0),
    TrainRecord(12626, "Kerala Express", "New Delhi", "Thiruvananthapuram", "11:25", "05:30", 3100.0, 65, 40, 3050.0),
    TrainRecord(12951, "Mumbai Rajdhani", "Mumbai Central", "New Delhi", "17:00", "08:32", 2400.0, 60, 5, 1384.0),
]

# --- 2. 10 Multi-Tier Priority Passengers ---
PHASE3_PRIORITY_PASSENGERS: List[Dict[str, Any]] = [
    {
        "id": "P3-WL101",
        "name": "Dr. Aarav Mehta",
        "age": 48,
        "priority": 1,
        "category": "VIP / Emergency / Medical",
        "trainNumber": 12001,
        "source": "New Delhi",
        "destination": "Bhopal",
        "bookedAt": 1700000100.0,
        "reason": "Cardiac surgeon on emergency organ transplant transit"
    },
    {
        "id": "P3-WL102",
        "name": "Hon. Justice S. S. Verma",
        "age": 62,
        "priority": 1,
        "category": "VIP / Emergency / Medical",
        "trainNumber": 12951,
        "source": "Mumbai Central",
        "destination": "New Delhi",
        "bookedAt": 1700000150.0,
        "reason": "Supreme Court Constitutional Bench urgent protocol"
    },
    {
        "id": "P3-WL201",
        "name": "Smt. Kamala Devi",
        "age": 82,
        "priority": 2,
        "category": "Senior Citizen / Divyangjan",
        "trainNumber": 12626,
        "source": "New Delhi",
        "destination": "Thiruvananthapuram",
        "bookedAt": 1700000200.0,
        "reason": "Senior citizen octogenarian wheelchair assistance"
    },
    {
        "id": "P3-WL202",
        "name": "Sh. R. Narayanan",
        "age": 79,
        "priority": 2,
        "category": "Senior Citizen / Divyangjan",
        "trainNumber": 12608,
        "source": "Chennai",
        "destination": "Bengaluru",
        "bookedAt": 1700000250.0,
        "reason": "Elderly heart patient traveling for medical consultation"
    },
    {
        "id": "P3-WL301",
        "name": "Major Vikram Rathore",
        "age": 36,
        "priority": 3,
        "category": "Defense Personnel",
        "trainNumber": 12431,
        "source": "Thiruvananthapuram",
        "destination": "Hazrat Nizamuddin",
        "bookedAt": 1700000300.0,
        "reason": "Indian Army operational deployment assignment"
    },
    {
        "id": "P3-WL302",
        "name": "Wing Commander Ananya Singh",
        "age": 39,
        "priority": 3,
        "category": "Defense Personnel",
        "trainNumber": 12951,
        "source": "Mumbai Central",
        "destination": "New Delhi",
        "bookedAt": 1700000350.0,
        "reason": "Indian Air Force Western Command official transit"
    },
    {
        "id": "P3-WL401",
        "name": "Siddharth Mehra",
        "age": 29,
        "priority": 4,
        "category": "Tatkal / Premium",
        "trainNumber": 12007,
        "source": "Hazrat Nizamuddin",
        "destination": "Agra Cantt",
        "bookedAt": 1700000400.0,
        "reason": "Urgent business corporate closing hearing"
    },
    {
        "id": "P3-WL402",
        "name": "Pooja Agarwal",
        "age": 24,
        "priority": 4,
        "category": "Tatkal / Premium",
        "trainNumber": 12424,
        "source": "New Delhi",
        "destination": "Varanasi",
        "bookedAt": 1700000450.0,
        "reason": "Civil Services Prelims Examination reporting"
    },
    {
        "id": "P3-WL501",
        "name": "Amit Sharma",
        "age": 26,
        "priority": 5,
        "category": "General Public",
        "trainNumber": 12001,
        "source": "New Delhi",
        "destination": "Bhopal",
        "bookedAt": 1700000500.0,
        "reason": "Standard passenger booking for family event"
    },
    {
        "id": "P3-WL502",
        "name": "Neha Das",
        "age": 23,
        "priority": 5,
        "category": "General Public",
        "trainNumber": 12259,
        "source": "Sealdah",
        "destination": "New Delhi",
        "bookedAt": 1700000550.0,
        "reason": "University semester break commuter"
    }
]

# --- 3. Initial MinHeap Items ---
PHASE3_HEAP_ITEMS: List[HeapItem] = [
    HeapItem(p["id"], p["name"], p["priority"], p["bookedAt"], p["category"])
    for p in PHASE3_PRIORITY_PASSENGERS
]

# --- 4. Dashboard Presets & Concept Scenarios ---
DASHBOARD_KPI_REFERENCE: Dict[str, Any] = {
    "totalTrains": 8,
    "totalDistance": 10742.0,
    "avgFare": 1756.25,
    "minFare": 550.0,
    "maxFare": 3400.0,
    "medianFare": 1500.0,
    "totalCapacity": 428,
    "totalAvailable": 197,
    "totalBooked": 231,
    "occupancyRate": 54.0,
    "priorityQueueSize": 10
}

DASHBOARD_PRESETS: Dict[str, Any] = {
    "all": {
        "label": "All Fleet (8 Trains)",
        "description": "Complete active 8-train fleet across India",
        "filters": {"query": "", "source": "ALL", "destination": "ALL", "category": "ALL", "minFare": 0.0, "maxFare": 100000.0, "minDistance": 0.0, "maxDistance": 100000.0, "availability": "ALL", "sortBy": "number"}
    },
    "premium": {
        "label": "Premium & High Speed",
        "description": "Vande Bharat, Rajdhani, Shatabdi and Gatimaan",
        "filters": {"query": "", "source": "ALL", "destination": "ALL", "category": "ALL", "minFare": 1500.0, "maxFare": 4000.0, "minDistance": 0.0, "maxDistance": 100000.0, "availability": "ALL", "sortBy": "fare_desc"}
    },
    "budget": {
        "label": "Budget Friendly (< Rs.1500)",
        "description": "Economical routes (Brindavan, Gatimaan, Garib Rath, Shatabdi)",
        "filters": {"query": "", "source": "ALL", "destination": "ALL", "category": "ALL", "minFare": 0.0, "maxFare": 1500.0, "minDistance": 0.0, "maxDistance": 100000.0, "availability": "ALL", "sortBy": "rate_per_km"}
    },
    "long_haul": {
        "label": "Long Haul (> 1000 km)",
        "description": "Cross-country routes (Kerala, Rajdhani, Garib Rath, Mumbai Rajdhani)",
        "filters": {"query": "", "source": "ALL", "destination": "ALL", "category": "ALL", "minFare": 0.0, "maxFare": 100000.0, "minDistance": 1000.0, "maxDistance": 100000.0, "availability": "ALL", "sortBy": "distance"}
    },
    "high_occupancy": {
        "label": "High Occupancy (> 75%)",
        "description": "High demand routes (Vande Bharat 100%, Mumbai Rajdhani 91.7%, Brindavan 79.2%, Garib Rath 75%)",
        "filters": {"query": "", "source": "ALL", "destination": "ALL", "category": "ALL", "minFare": 0.0, "maxFare": 100000.0, "minDistance": 0.0, "maxDistance": 100000.0, "availability": "LIMITED", "sortBy": "occupancy"}
    }
}

CONCEPT_SCENARIOS: Dict[str, Any] = {
    "mergeSortKeys": [
        {"field": "number", "label": "Train Number (#12001 -> #12951)", "ascending": True},
        {"field": "name", "label": "Alphabetical Train Name (A -> Z)", "ascending": True},
        {"field": "baseFare", "label": "Base Fare (Rs.550 -> Rs.3400)", "ascending": True},
        {"field": "distance", "label": "Route Distance (188km -> 3050km)", "ascending": True},
        {"field": "occupancy", "label": "Seat Occupancy % (Highest -> Lowest)", "ascending": False}
    ],
    "binarySearchNumberCases": [
        {"caseType": "BEST_CASE", "targetNumber": 12424, "expectedSteps": 1, "notes": "Index [3] checked first"},
        {"caseType": "LEFT_HALF", "targetNumber": 12001, "expectedSteps": 3, "notes": "Index [0] found in 3 steps"},
        {"caseType": "RIGHT_HALF", "targetNumber": 12951, "expectedSteps": 3, "notes": "Index [7] found in 3 steps"},
        {"caseType": "NOT_FOUND", "targetNumber": 99999, "expectedSteps": 4, "notes": "Terminates gracefully in 4 steps"}
    ],
    "binarySearchNameCases": [
        {"caseType": "LETTER_B", "targetName": "Brindavan Express", "expectedResult": 12608},
        {"caseType": "LETTER_K", "targetName": "Kerala Express", "expectedResult": 12626},
        {"caseType": "LETTER_R", "targetName": "Rajdhani Express", "expectedResult": 12431},
        {"caseType": "LETTER_V", "targetName": "Vande Bharat Express", "expectedResult": 12424},
        {"caseType": "NOT_FOUND", "targetName": "Bullet Express", "expectedResult": None}
    ],
    "priorityDispatchOrder": [
        "P3-WL101", "P3-WL102", "P3-WL201", "P3-WL202", "P3-WL301",
        "P3-WL302", "P3-WL401", "P3-WL402", "P3-WL501", "P3-WL502"
    ]
}

BENCHMARK_SUITES: Dict[str, Any] = {
    "sizes": [8, 16, 32, 64, 128],
    "algorithms": ["merge_sort", "quick_sort", "insertion_sort", "binary_search", "linear_search"]
}

# --- 5. Helper Accessors ---
def get_phase3_trains() -> List[TrainRecord]:
    return list(PHASE3_TRAINS)

def get_phase3_priority_passengers() -> List[Dict[str, Any]]:
    return list(PHASE3_PRIORITY_PASSENGERS)

def get_phase3_heap_items() -> List[HeapItem]:
    return [HeapItem(p["id"], p["name"], p["priority"], p["bookedAt"], p["category"]) for p in PHASE3_PRIORITY_PASSENGERS]

def get_concept_scenario(key: str) -> Any:
    return CONCEPT_SCENARIOS.get(key)

def get_dashboard_kpis() -> Dict[str, Any]:
    return dict(DASHBOARD_KPI_REFERENCE)

def generate_benchmark_dataset(size: int = 100) -> List[TrainRecord]:
    records = []
    base_count = len(PHASE3_TRAINS)
    for i in range(size):
        ref = PHASE3_TRAINS[i % base_count]
        records.append(TrainRecord(
            number=12000 + i,
            name=f"{ref.name} Replica {i+1}",
            source=ref.source,
            destination=ref.destination,
            departure=ref.departure,
            arrival=ref.arrival,
            base_fare=round(ref.base_fare + (i * 12.5), 2),
            total_seats=ref.total_seats,
            available_seats=max(0, ref.available_seats - (i % 10)),
            distance=ref.distance
        ))
    return records

def to_dict_export() -> Dict[str, Any]:
    return {
        "kpiReference": DASHBOARD_KPI_REFERENCE,
        "trains": [t.to_dict() for t in PHASE3_TRAINS],
        "priorityWaitlist": PHASE3_PRIORITY_PASSENGERS,
        "dashboardPresets": DASHBOARD_PRESETS,
        "conceptScenarios": CONCEPT_SCENARIOS
    }

if __name__ == "__main__":
    print("=" * 60)
    print(" Phase 3 Dataset Loaded Successfully!")
    print(f" Total Trains: {len(PHASE3_TRAINS)}")
    print(f" Total Priority Passengers: {len(PHASE3_PRIORITY_PASSENGERS)}")
    print(f" Total Heap Items: {len(PHASE3_HEAP_ITEMS)}")
    print("=" * 60)
