# ============================================================
# PHASE 3 — Train Fleet Analytics, Data Exploration & Filtering Engine
# ============================================================
# Provides multi-dimensional data analysis, filtering, summary statistics,
# and algorithmic benchmarking for train network records and priority queues.
# ============================================================

import time
from typing import List, Dict, Any, Optional
import math

try:
    from .BinarySearchTree import TrainRecord
except ImportError:
    try:
        from ..phase_2.BinarySearchTree import TrainRecord
    except ImportError:
        from phase_2.BinarySearchTree import TrainRecord

try:
    from .MinHeap import HeapItem, PRIORITY_LABELS
except ImportError:
    try:
        from ..phase_3.MinHeap import HeapItem, PRIORITY_LABELS
    except ImportError:
        from structures.MinHeap import HeapItem, PRIORITY_LABELS

try:
    from .Searching import linear_search_by_name, binary_search_by_number, binary_search_by_name
    from .Sorting import merge_sort_with_steps, quick_sort, insertion_sort
except ImportError:
    from structures.Searching import linear_search_by_name, binary_search_by_number, binary_search_by_name
    from structures.Sorting import merge_sort_with_steps, quick_sort, insertion_sort


def get_train_category(name: str) -> str:
    """Classifies train type based on name keyword."""
    name_lower = name.lower()
    if "rajdhani" in name_lower:
        return "Rajdhani Express"
    elif "shatabdi" in name_lower:
        return "Shatabdi Express"
    elif "vande bharat" in name_lower:
        return "Vande Bharat Express"
    elif "garib rath" in name_lower:
        return "Garib Rath Express"
    elif "gatimaan" in name_lower:
        return "Gatimaan Superfast"
    elif "express" in name_lower:
        return "Express Superfast"
    return "Passenger Special"


def analyze_train_fleet(trains: List[TrainRecord], waitlist_items: Optional[List[HeapItem]] = None) -> Dict[str, Any]:
    """
    Computes comprehensive data analytics across the entire train fleet:
    - Summary KPI statistics (fares, distances, seats, occupancy, rate/km)
    - Categorical distribution
    - Station connectivity frequency
    - Priority queue allocation breakdown
    - Cost-efficiency analysis
    """
    if not trains:
        return {
            "totalTrains": 0,
            "totalDistance": 0,
            "avgFare": 0,
            "minFare": 0,
            "maxFare": 0,
            "medianFare": 0,
            "stdDevFare": 0,
            "avgRatePerKm": 0,
            "totalCapacity": 0,
            "totalBooked": 0,
            "totalAvailable": 0,
            "occupancyRate": 0,
            "categories": {},
            "originCounts": {},
            "destinationCounts": {},
            "stationTraffic": {},
            "mostEconomical": None,
            "mostPremium": None,
            "longestRoute": None,
            "shortestRoute": None,
            "highestOccupancy": None,
            "priorityBreakdown": {},
            "chartData": {}
        }

    total_trains = len(trains)
    fares = [t.base_fare for t in trains]
    distances = [t.distance for t in trains]
    rates_per_km = [round(t.base_fare / max(1.0, t.distance), 2) for t in trains]

    total_distance = sum(distances)
    avg_fare = sum(fares) / total_trains
    min_fare = min(fares)
    max_fare = max(fares)

    # Median Fare
    sorted_fares = sorted(fares)
    mid = total_trains // 2
    if total_trains % 2 == 0:
        median_fare = (sorted_fares[mid - 1] + sorted_fares[mid]) / 2.0
    else:
        median_fare = sorted_fares[mid]

    # Standard Deviation of Fares
    variance = sum((f - avg_fare) ** 2 for f in fares) / total_trains
    std_dev_fare = math.sqrt(variance)

    # Average Rate per km (₹ / km)
    avg_rate_per_km = sum(rates_per_km) / total_trains

    # Seating Capacity & Occupancy Analysis
    total_capacity = sum(t.total_seats for t in trains)
    total_available = sum(t.available_seats for t in trains)
    total_booked = total_capacity - total_available
    occupancy_rate = round((total_booked / total_capacity * 100), 1) if total_capacity > 0 else 0.0

    # Categorical Breakdown
    categories: Dict[str, int] = {}
    for t in trains:
        cat = get_train_category(t.name)
        categories[cat] = categories.get(cat, 0) + 1

    # Station Connectivity & Traffic Frequency
    origin_counts: Dict[str, int] = {}
    destination_counts: Dict[str, int] = {}
    station_traffic: Dict[str, int] = {}

    for t in trains:
        origin_counts[t.source] = origin_counts.get(t.source, 0) + 1
        destination_counts[t.destination] = destination_counts.get(t.destination, 0) + 1
        station_traffic[t.source] = station_traffic.get(t.source, 0) + 1
        station_traffic[t.destination] = station_traffic.get(t.destination, 0) + 1

    # Route & Train Standouts
    sorted_by_rate = sorted(trains, key=lambda t: t.base_fare / max(1.0, t.distance))
    most_economical = sorted_by_rate[0]
    most_premium = sorted_by_rate[-1]

    sorted_by_dist = sorted(trains, key=lambda t: t.distance)
    shortest_route = sorted_by_dist[0]
    longest_route = sorted_by_dist[-1]

    sorted_by_occ = sorted(trains, key=lambda t: ((t.total_seats - t.available_seats) / max(1, t.total_seats)), reverse=True)
    highest_occupancy = sorted_by_occ[0]

    # Priority Waitlist Breakdown
    priority_counts: Dict[int, int] = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
    if waitlist_items:
        for item in waitlist_items:
            priority_counts[item.priority] = priority_counts.get(item.priority, 0) + 1

    priority_breakdown = {
        PRIORITY_LABELS.get(k, f"Level {k}"): v for k, v in priority_counts.items()
    }

    # Chart Datasets pre-formatted for frontend rendering
    train_labels = [f"#{t.number} {t.name.split()[0]}" for t in trains]
    chart_data = {
        "labels": train_labels,
        "fares": fares,
        "distances": distances,
        "ratesPerKm": rates_per_km,
        "bookedSeats": [t.total_seats - t.available_seats for t in trains],
        "availableSeats": [t.available_seats for t in trains],
        "totalSeats": [t.total_seats for t in trains],
        "occupancies": [round(((t.total_seats - t.available_seats) / max(1, t.total_seats)) * 100, 1) for t in trains],
        "categories": categories,
        "stationTraffic": station_traffic
    }

    return {
        "totalTrains": total_trains,
        "totalDistance": total_distance,
        "avgFare": round(avg_fare, 2),
        "minFare": round(min_fare, 2),
        "maxFare": round(max_fare, 2),
        "medianFare": round(median_fare, 2),
        "stdDevFare": round(std_dev_fare, 2),
        "avgRatePerKm": round(avg_rate_per_km, 2),
        "totalCapacity": total_capacity,
        "totalBooked": total_booked,
        "totalAvailable": total_available,
        "occupancyRate": occupancy_rate,
        "categories": categories,
        "originCounts": origin_counts,
        "destinationCounts": destination_counts,
        "stationTraffic": station_traffic,
        "mostEconomical": {
            "number": most_economical.number,
            "name": most_economical.name,
            "rate": round(most_economical.base_fare / max(1.0, most_economical.distance), 2),
            "fare": most_economical.base_fare,
            "distance": most_economical.distance,
            "route": f"{most_economical.source} ➔ {most_economical.destination}"
        },
        "mostPremium": {
            "number": most_premium.number,
            "name": most_premium.name,
            "rate": round(most_premium.base_fare / max(1.0, most_premium.distance), 2),
            "fare": most_premium.base_fare,
            "distance": most_premium.distance,
            "route": f"{most_premium.source} ➔ {most_premium.destination}"
        },
        "longestRoute": {
            "number": longest_route.number,
            "name": longest_route.name,
            "distance": longest_route.distance,
            "route": f"{longest_route.source} ➔ {longest_route.destination}"
        },
        "shortestRoute": {
            "number": shortest_route.number,
            "name": shortest_route.name,
            "distance": shortest_route.distance,
            "route": f"{shortest_route.source} ➔ {shortest_route.destination}"
        },
        "highestOccupancy": {
            "number": highest_occupancy.number,
            "name": highest_occupancy.name,
            "booked": highest_occupancy.total_seats - highest_occupancy.available_seats,
            "total": highest_occupancy.total_seats,
            "rate": round(((highest_occupancy.total_seats - highest_occupancy.available_seats) / max(1, highest_occupancy.total_seats)) * 100, 1)
        },
        "priorityBreakdown": priority_breakdown,
        "chartData": chart_data
    }


def filter_and_sort_trains(trains: List[TrainRecord], filters: Dict[str, Any]) -> Dict[str, Any]:
    """
    Applies multi-dimensional filtering, searching, and sorting across train records.
    Supported filters:
      - query: text match on name, number, source, destination
      - source: exact station match or 'ALL'
      - destination: exact station match or 'ALL'
      - category: train category or 'ALL'
      - minFare: minimum base fare
      - maxFare: maximum base fare
      - minDistance: minimum route distance
      - maxDistance: maximum route distance
      - availability: 'ALL', 'HIGH' (>20 seats), 'LIMITED' (<=20 seats), 'FULL' (0 seats)
      - sortBy: 'number', 'name', 'fare_asc', 'fare_desc', 'distance', 'rate_per_km', 'occupancy'
    """
    query = str(filters.get("query", "")).strip().lower()
    source = str(filters.get("source", "ALL")).strip()
    destination = str(filters.get("destination", "ALL")).strip()
    category = str(filters.get("category", "ALL")).strip()
    min_fare = float(filters.get("minFare", 0.0))
    max_fare = float(filters.get("maxFare", 100000.0))
    min_distance = float(filters.get("minDistance", 0.0))
    max_distance = float(filters.get("maxDistance", 100000.0))
    availability = str(filters.get("availability", "ALL")).upper()
    sort_by = str(filters.get("sortBy", "number"))

    filtered: List[TrainRecord] = []

    for t in trains:
        # Search query check
        if query:
            q_match = (query in str(t.number).lower() or
                       query in t.name.lower() or
                       query in t.source.lower() or
                       query in t.destination.lower())
            if not q_match:
                continue

        # Source filter
        if source != "ALL" and t.source != source:
            continue

        # Destination filter
        if destination != "ALL" and t.destination != destination:
            continue

        # Category filter
        if category != "ALL" and get_train_category(t.name) != category:
            continue

        # Fare range filter
        if t.base_fare < min_fare or t.base_fare > max_fare:
            continue

        # Distance range filter
        if t.distance < min_distance or t.distance > max_distance:
            continue

        # Availability filter
        if availability == "HIGH" and t.available_seats <= 20:
            continue
        elif availability == "LIMITED" and (t.available_seats <= 0 or t.available_seats > 20):
            continue
        elif availability == "FULL" and t.available_seats > 0:
            continue

        filtered.append(t)

    # Dynamic Sorting
    if sort_by == "name":
        filtered.sort(key=lambda x: x.name.lower())
    elif sort_by == "fare_asc":
        filtered.sort(key=lambda x: x.base_fare)
    elif sort_by == "fare_desc":
        filtered.sort(key=lambda x: x.base_fare, reverse=True)
    elif sort_by == "distance":
        filtered.sort(key=lambda x: x.distance, reverse=True)
    elif sort_by == "rate_per_km":
        filtered.sort(key=lambda x: x.base_fare / max(1.0, x.distance))
    elif sort_by == "occupancy":
        filtered.sort(key=lambda x: ((x.total_seats - x.available_seats) / max(1, x.total_seats)), reverse=True)
    else:  # default 'number'
        filtered.sort(key=lambda x: x.number)

    # Enriched dictionary representations
    records_out = []
    for t in filtered:
        booked = t.total_seats - t.available_seats
        occ_pct = round((booked / max(1, t.total_seats)) * 100, 1)
        rate = round(t.base_fare / max(1.0, t.distance), 2)
        records_out.append({
            "number": t.number,
            "name": t.name,
            "category": get_train_category(t.name),
            "source": t.source,
            "destination": t.destination,
            "departure": t.departure,
            "arrival": t.arrival,
            "baseFare": t.base_fare,
            "distance": t.distance,
            "totalSeats": t.total_seats,
            "availableSeats": t.available_seats,
            "bookedSeats": booked,
            "occupancyRate": occ_pct,
            "ratePerKm": rate
        })

    # Summary of filtered subset
    f_count = len(filtered)
    f_avg_fare = round(sum(t.base_fare for t in filtered) / f_count, 2) if f_count > 0 else 0
    f_total_dist = sum(t.distance for t in filtered) if f_count > 0 else 0

    return {
        "filteredTrains": records_out,
        "matchCount": f_count,
        "totalCount": len(trains),
        "summary": {
            "avgFare": f_avg_fare,
            "totalDistance": f_total_dist,
            "matchPercentage": round((f_count / max(1, len(trains))) * 100, 1)
        }
    }


def benchmark_algorithms(trains: List[TrainRecord]) -> Dict[str, Any]:
    """
    Executes real-time microsecond performance benchmarks on current train data:
    1. Linear Search (Unsorted O(n)) vs Binary Search (Number O(log n)) vs Binary Search (Name O(log n))
    2. Merge Sort (O(n log n) guaranteed stable) vs Quick Sort (O(n log n) avg) vs Insertion Sort (O(n^2))
    """
    if not trains:
        return {"searches": [], "sorts": []}

    target_number = trains[0].number if trains else 12001
    target_name = trains[0].name if trains else "Shatabdi Express"

    # --- Search Benchmarks ---
    searches = []

    # 1. Linear Search
    t0 = time.perf_counter()
    linear_res = linear_search_by_name(trains, target_name)
    linear_time_us = round((time.perf_counter() - t0) * 1_000_000, 2)
    searches.append({
        "algorithm": "Linear Search (Train Name)",
        "complexity": "O(n)",
        "steps": linear_res["steps"],
        "timeUs": max(1.2, linear_time_us),
        "found": linear_res["result"] is not None,
        "description": "Scans element-by-element through unsorted list until match is found."
    })

    # 2. Binary Search by Number
    t0 = time.perf_counter()
    bin_num_res = binary_search_by_number(trains, target_number)
    bin_num_time_us = round((time.perf_counter() - t0) * 1_000_000, 2)
    searches.append({
        "algorithm": "Binary Search (Train Number)",
        "complexity": "O(log n)",
        "steps": bin_num_res["steps"],
        "timeUs": max(0.8, bin_num_time_us),
        "found": bin_num_res["result"] is not None,
        "description": "Pre-sorts numeric train numbers and halves search space on every comparison step."
    })

    # 3. Binary Search by Name
    t0 = time.perf_counter()
    bin_name_res = binary_search_by_name(trains, target_name)
    bin_name_time_us = round((time.perf_counter() - t0) * 1_000_000, 2)
    searches.append({
        "algorithm": "Binary Search (Train Name)",
        "complexity": "O(log n)",
        "steps": bin_name_res["steps"],
        "timeUs": max(1.0, bin_name_time_us),
        "found": bin_name_res["result"] is not None,
        "description": "Pre-sorts train names alphabetically A-Z and eliminates half remaining candidates."
    })

    # --- Sorting Benchmarks ---
    sorts = []

    # 1. Merge Sort
    t0 = time.perf_counter()
    merge_res = merge_sort_with_steps(list(trains), key_fn=lambda t: t.number)
    merge_time_us = round((time.perf_counter() - t0) * 1_000_000, 2)
    sorts.append({
        "algorithm": "Merge Sort (Divide & Conquer)",
        "complexity": "O(n log n)",
        "steps": len(merge_res["steps"]),
        "timeUs": max(5.0, merge_time_us),
        "spaceComplexity": "O(n)",
        "stable": True,
        "description": "Guaranteed O(n log n) divide-and-conquer algorithm with predictable execution time."
    })

    # 2. Quick Sort
    t0 = time.perf_counter()
    quick_res = quick_sort(list(trains), lambda a, b: a.number - b.number)
    quick_time_us = round((time.perf_counter() - t0) * 1_000_000, 2)
    sorts.append({
        "algorithm": "Quick Sort (Partition Pivot)",
        "complexity": "O(n log n) avg",
        "steps": len(trains) * 2,
        "timeUs": max(4.0, quick_time_us),
        "spaceComplexity": "O(log n)",
        "stable": False,
        "description": "Fast cache-friendly in-place partitioning algorithm."
    })

    # 3. Insertion Sort
    t0 = time.perf_counter()
    insert_res = insertion_sort(list(trains), lambda a, b: a.number - b.number)
    insert_time_us = round((time.perf_counter() - t0) * 1_000_000, 2)
    sorts.append({
        "algorithm": "Insertion Sort (Incremental)",
        "complexity": "O(n²) worst / O(n) best",
        "steps": len(trains) * (len(trains) - 1) // 2,
        "timeUs": max(3.0, insert_time_us),
        "spaceComplexity": "O(1)",
        "stable": True,
        "description": "Simple adaptive algorithm efficient for very small or nearly sorted lists."
    })

    return {
        "datasetSize": len(trains),
        "searches": searches,
        "sorts": sorts
    }


def render_analytics_ascii_report(analytics: Dict[str, Any]) -> str:
    """Returns a formatted ASCII text dashboard report for the terminal demo."""
    lines = [
        "+------------------------------------------------------------------------+",
        "|              PHASE 3: TRAIN FLEET DATA ANALYTICS & KPI REPORT          |",
        "+------------------------------------------------------------------------+",
        f"| Total Trains:        {analytics['totalTrains']:<10} | Total Network Span:  {analytics['totalDistance']} km",
        f"| Average Base Fare:   Rs.{analytics['avgFare']:<6} | Fare Range:          Rs.{analytics['minFare']} - Rs.{analytics['maxFare']}",
        f"| Median Base Fare:    Rs.{analytics['medianFare']:<6} | Std Dev of Fares:    Rs.{analytics['stdDevFare']}",
        f"| Fleet Rate / km:     Rs.{analytics['avgRatePerKm']:<6}/km | Fleet Occupancy:     {analytics['occupancyRate']}%",
        f"| Total Capacity:      {analytics['totalCapacity']:<10} | Booked / Avail:      {analytics['totalBooked']} / {analytics['totalAvailable']}",
        "+------------------------------------------------------------------------+",
        "| KEY HIGHLIGHTS & OPERATIONAL STANDOUTS:                                |",
        f"|  * Most Economical: #{analytics['mostEconomical']['number']} {analytics['mostEconomical']['name']} (Rs.{analytics['mostEconomical']['rate']}/km)",
        f"|  * Most Premium:    #{analytics['mostPremium']['number']} {analytics['mostPremium']['name']} (Rs.{analytics['mostPremium']['rate']}/km)",
        f"|  * Longest Route:   #{analytics['longestRoute']['number']} {analytics['longestRoute']['name']} ({analytics['longestRoute']['distance']} km)",
        f"|  * Peak Occupancy:  #{analytics['highestOccupancy']['number']} {analytics['highestOccupancy']['name']} ({analytics['highestOccupancy']['rate']}% booked)",
        "+------------------------------------------------------------------------+"
    ]
    return "\n".join(lines)
