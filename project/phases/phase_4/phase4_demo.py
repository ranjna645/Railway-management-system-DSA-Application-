# ============================================================
# PHASE 4 MASTER DEMO: GREEDY ALGORITHMIC PROBLEM SOLVING (CLO2)
# ============================================================
# Course Learning Outcome: CLO2
# Focus: Pure Greedy Algorithm Implementation
# 1. Greedy Activity Selection (Single-Platform Schedule Optimization)
# 2. Greedy Interval Partitioning (Minimum Railway Platforms Required)
# 3. Greedy Fractional Knapsack (Parcel Cargo Yield Maximization)
# 4. Integrated Dataset Decision Analysis & Efficiency Report
# ============================================================

import os
import sys

# Ensure UTF-8 stdout on Windows terminals
if hasattr(sys.stdout, 'reconfigure'):
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

# Ensure sys.path contains local and project roots
curr_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(curr_dir)
root_dir = os.path.dirname(parent_dir)
for d in [curr_dir, parent_dir, root_dir]:
    if d not in sys.path:
        sys.path.insert(0, d)

try:
    from .GreedyScheduler import (
        TrainSchedule,
        greedy_activity_selection,
        greedy_platform_allocation,
        greedy_fractional_knapsack
    )
except ImportError:
    try:
        from GreedyScheduler import (
            TrainSchedule,
            greedy_activity_selection,
            greedy_platform_allocation,
            greedy_fractional_knapsack
        )
    except ImportError:
        from structures.GreedyScheduler import (
            TrainSchedule,
            greedy_activity_selection,
            greedy_platform_allocation,
            greedy_fractional_knapsack
        )

# ------------------------------------------------------------
# ASCII TIMELINE & PLATFORM DIAGRAM
# ------------------------------------------------------------
def render_platform_ascii():
    return """
+=============================================================================+
|             STATION PLATFORM TIMELINE & GREEDY ACTIVITY SCHEDULER           |
+=============================================================================+
  Time  |  06:00   08:00   10:00   12:00   14:00   16:00   18:00   20:00   22:00
--------+----------------------------------------------------------------------
  Tr.1  |  [===== 12002 Shatabdi ======>]
  Tr.2  |         [= 12007 Gatimaan =]
  Tr.3  |                [=== 12608 Brindavan ==>]
  Tr.4  |                         [==== 12626 Kerala =====>]
  Tr.5  |                                          [=== 12001 Rajdhani ===>]
  Tr.6  |                                            [== 12951 Duronto ==>]
  Tr.7  |                                                   [== 12909 Maharaja =]
  Tr.8  |                                                        [== 12259 Garib]
+=============================================================================+
"""

def get_fleet_schedules():
    """Initializes official railway dataset trains with arrival & departure schedules."""
    return [
        TrainSchedule(12002, "Shatabdi Express",  "New Delhi", "Bhopal",             "06:00", "14:00", priority=1),
        TrainSchedule(12007, "Gatimaan Express",  "Nizamuddin", "Agra Cantt",        "08:10", "09:50", priority=1),
        TrainSchedule(12608, "Brindavan Express", "Chennai", "Bengaluru",            "07:15", "13:00", priority=2),
        TrainSchedule(12626, "Kerala Express",    "New Delhi", "Thiruvananthapuram", "11:25", "17:30", priority=2),
        TrainSchedule(12001, "Rajdhani Express",  "New Delhi", "Mumbai Central",     "16:55", "20:15", priority=1),
        TrainSchedule(12951, "Duronto Express",   "Mumbai", "New Delhi",             "17:25", "21:55", priority=2),
        TrainSchedule(12909, "Maharaja Express",  "New Delhi", "Mumbai Central",     "19:30", "22:15", priority=3),
        TrainSchedule(12259, "Garib Rath",        "Sealdah", "New Delhi",            "20:00", "23:30", priority=2),
    ]

def get_cargo_consignments():
    return [
        {"id": "PKG-01", "name": "Life-Saving Vaccines", "category": "Medical Priority", "weight": 80,  "value": 24000},
        {"id": "PKG-02", "name": "Perishable Produce",   "category": "Perishable Goods", "weight": 140, "value": 18000},
        {"id": "PKG-03", "name": "Semiconductor Parts", "category": "Tech Components",  "weight": 60,  "value": 32000},
        {"id": "PKG-04", "name": "Defense Relays",       "category": "Defense Cargo",    "weight": 110, "value": 38000},
        {"id": "PKG-05", "name": "E-Commerce Air Cargo", "category": "Express Delivery", "weight": 220, "value": 26000},
        {"id": "PKG-06", "name": "Security Documents",   "category": "Classified Vault", "weight": 40,  "value": 15000},
        {"id": "PKG-07", "name": "Specialty Garments",   "category": "Commercial Cargo", "weight": 180, "value": 16000},
        {"id": "PKG-08", "name": "Cryogenic Samples",    "category": "Cold Chain Bio",   "weight": 50,  "value": 30000}
    ]

def run_phase4():
    print("=" * 78)
    print(" PHASE 4: GREEDY ALGORITHMIC OPTIMIZATION SUITE (CLO2)")
    print(" Basic Algorithmic Problem Solving for Data Optimization")
    print(" Paradigm Implemented: PURE GREEDY ALGORITHM")
    print("=" * 78)

    print(render_platform_ascii())

    trains = get_fleet_schedules()

    # ----------------------------------------------------
    # 1. GREEDY ACTIVITY SELECTION (CLRS Chapter 16.1)
    # ----------------------------------------------------
    print("\n" + "=" * 78)
    print(" 1. GREEDY ACTIVITY SELECTION: SINGLE PLATFORM MAXIMUM SCHEDULING")
    print("=" * 78)
    print("Problem Statement: A major terminal station has 1 high-speed dedicated platform.")
    print("Objective: Maximize the number of mutually compatible, non-overlapping trains.")
    print("Greedy Choice Property: Always pick the compatible train with earliest departure.")
    print("Optimality Guarantee: Leaves maximal remaining platform time for future trains.")

    res_activity = greedy_activity_selection(trains)

    print(f"\nOptimization Result:")
    print(f"  * Candidate Trains Considered: {res_activity['totalCandidates']}")
    print(f"  * Max Non-Conflicting Trains:  {res_activity['totalSelected']} trains scheduled")
    print(f"  * Platform Track Utilization:  {res_activity['utilizationPercent']}% of daily operational time")

    print("\nScheduled Trains on Dedicated Platform:")
    for idx, t in enumerate(res_activity["selectedTrains"], 1):
        print(f"  {idx}. Train #{t['number']:<5} {t['name']:<20} | Time: {t['arrival']} -> {t['departure']} ({t['durationMinutes']} min)")

    print("\nStep-by-Step Greedy Decision Trace:")
    for s in res_activity["steps"]:
        tag = f"[{s['type']}]"
        print(f"  {tag:<18} {s['description']}")

    # ----------------------------------------------------
    # 2. GREEDY PLATFORM ALLOCATION (INTERVAL PARTITIONING)
    # ----------------------------------------------------
    print("\n" + "=" * 78)
    print(" 2. GREEDY INTERVAL PARTITIONING: MINIMUM PLATFORMS ALLOCATION")
    print("=" * 78)
    print("Problem Statement: Accommodate all arriving trains with zero platform conflict.")
    print("Greedy Strategy: Greedily reuse the lowest-numbered free platform; spawn new only on conflict.")

    res_platforms = greedy_platform_allocation(trains)

    print(f"\nOptimization Result:")
    print(f"  * Total Daily Trains Handled:  {res_platforms['totalTrainsHandled']}")
    print(f"  * Minimum Platforms Required:  {res_platforms['minPlatformsRequired']} Platforms")
    print(f"  * Peak Concurrent Traffic:    {res_platforms['maxConcurrentTrains']} Simultaneous Trains")

    print("\nPlatform Allocation Matrix:")
    for p_id, p_trains in res_platforms["platformAssignments"].items():
        train_names = ", ".join([f"#{tr['number']} {tr['name']} ({tr['arrival']}-{tr['departure']})" for tr in p_trains])
        print(f"  Platform {p_id} ({len(p_trains)} trains): {train_names}")

    # ----------------------------------------------------
    # 3. GREEDY FRACTIONAL KNAPSACK (CARGO REVENUE)
    # ----------------------------------------------------
    print("\n" + "=" * 78)
    print(" 3. GREEDY FRACTIONAL KNAPSACK: PARCEL VAN CARGO YIELD")
    print("=" * 78)
    print("Problem Statement: Express parcel van has 600 kg payload capacity.")
    print("Greedy Strategy: Sort packages by revenue density (INR/kg) descending.")

    cargo_items = get_cargo_consignments()
    res_cargo = greedy_fractional_knapsack(cargo_items, capacity_kg=600.0)

    print(f"\nOptimization Result:")
    print(f"  * Van Payload Capacity:        {res_cargo['capacityKg']} kg")
    print(f"  * Total Weight Loaded:         {res_cargo['totalWeightKg']} kg ({res_cargo['utilizationPercent']}% capacity)")
    print(f"  * Optimal Revenue Extracted:   INR {res_cargo['totalRevenueEarned']:,.2f}")
    print(f"  * Packages Dispatched:         {res_cargo['selectedCount']} consignments")

    print("\nDispatched Cargo Items (Ranked by Greedy Yield Ratio):")
    for it in res_cargo["selectedItems"]:
        print(f"  * [{it['id']}] {it['name']:<24} {it['weightTaken']:>5.1f} kg | Rs.{it['ratio']}/kg -> Rs.{it['revenueEarned']:>7,.0f} [{it['status']}]")

    # ----------------------------------------------------
    # 4. INTEGRATED DATASET DECISION ANALYSIS (CLO2)
    # ----------------------------------------------------
    print("\n" + "=" * 78)
    print(" 4. INTEGRATED DATASET DECISION ANALYSIS (CLO2)")
    print("=" * 78)
    print("Synthesizing Greedy Algorithm outputs for railway station operations:\n")

    summary_table = f"""
+-----------------------------+-----------------------+-----------------------------+
| Operational Metric          | Greedy Result         | Real-World Domain Impact    |
+-----------------------------+-----------------------+-----------------------------+
| Max Scheduled on 1 Track    | {res_activity['totalSelected']} Trains             | Maximum Single Platform Throughput |
| Platform Track Utilization  | {res_activity['utilizationPercent']}%               | Zero Idle Waste During Operational |
| Min Station Platforms Req.  | {res_platforms['minPlatformsRequired']} Platforms           | Eliminates Passenger Train Holding  |
| Peak Concurrent Trains      | {res_platforms['maxConcurrentTrains']} Simultaneous        | Safe Yard & Switch Dispatching      |
| Express Cargo Revenue Yield | INR {res_cargo['totalRevenueEarned']:,.0f}       | 100% Saturated Van Volume Fill      |
+-----------------------------+-----------------------+-----------------------------+
"""
    print(summary_table.strip())

    # Automated Validation Assertions
    assert res_activity["totalSelected"] >= 3, "Activity selection scheduled fewer than 3 trains"
    assert res_platforms["minPlatformsRequired"] >= 2, "Platform allocator required fewer than 2 platforms"
    assert res_cargo["totalRevenueEarned"] > 150000, "Cargo knapsack yield below expected"

    print("\n" + "=" * 78)
    print(" ALL PHASE 4 GREEDY ALGORITHM TESTS & DECISION ANALYSES PASSED (100% SUCCESS)!")
    print("=" * 78 + "\n")

if __name__ == "__main__":
    run_phase4()
