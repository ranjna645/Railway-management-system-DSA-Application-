# ============================================================
# PHASE 3 Terminal Demonstration: Searching, Sorting & Priority
# ============================================================

import os
import sys
import time

# Ensure current directory and parent directories are in sys.path
curr_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(curr_dir)
root_dir = os.path.dirname(parent_dir)
for d in [curr_dir, parent_dir, root_dir]:
    if d not in sys.path:
        sys.path.insert(0, d)

try:
    from .Searching import linear_search_by_name, binary_search_by_number, binary_search_by_name, render_binary_search_diagram
    from .Sorting import merge_sort_with_steps, quick_sort, insertion_sort, sort_by_fare, sort_by_departure, render_merge_sort_diagram
    from .MinHeap import MinHeap, HeapItem, PriorityProcessor, PRIORITY_LABELS, render_min_heap_diagram
except ImportError:
    try:
        from Searching import linear_search_by_name, binary_search_by_number, binary_search_by_name, render_binary_search_diagram
        from Sorting import merge_sort_with_steps, quick_sort, insertion_sort, sort_by_fare, sort_by_departure, render_merge_sort_diagram
        from MinHeap import MinHeap, HeapItem, PriorityProcessor, PRIORITY_LABELS, render_min_heap_diagram
    except ImportError:
        from structures.Searching import linear_search_by_name, binary_search_by_number, binary_search_by_name, render_binary_search_diagram
        from structures.Sorting import merge_sort_with_steps, quick_sort, insertion_sort, sort_by_fare, sort_by_departure, render_merge_sort_diagram
        from structures.MinHeap import MinHeap, HeapItem, PriorityProcessor, PRIORITY_LABELS, render_min_heap_diagram

try:
    from phase_2.BinarySearchTree import TrainRecord
except ImportError:
    try:
        from ..phase_2.BinarySearchTree import TrainRecord
    except ImportError:
        from structures.BinarySearchTree import TrainRecord

def run_phase3():
    print("=" * 70)
    print(" PHASE 3 DEMO — Search, Merge Sort & Priority-Based Processing")
    print(" Merge Sort (Train Numbers with Trace), Binary Search (Train Name), Min-Heap Priority")
    print("=" * 70)

    trains = [
        TrainRecord(12951, "Mumbai Rajdhani", "MMCT", "NDLS", "17:00", "08:32", 2400.0, 10, 10, 1384.0),
        TrainRecord(12001, "Shatabdi Express", "NDLS", "BPL", "06:00", "14:30", 1250.0, 5, 5, 700.0),
        TrainRecord(12431, "Rajdhani Express", "TVC", "NZM", "19:15", "12:35", 3400.0, 6, 6, 2848.0),
        TrainRecord(12259, "Garib Rath Express", "SDAH", "NDLS", "20:00", "12:40", 850.0, 4, 4, 1450.0),
        TrainRecord(12626, "Kerala Express", "NDLS", "TVC", "20:10", "19:00", 1850.0, 5, 5, 3030.0),
        TrainRecord(12007, "Gatimaan Express", "NZM", "AGC", "08:10", "09:50", 750.0, 4, 4, 188.0),
        TrainRecord(12424, "Vande Bharat Express", "NDLS", "BSB", "06:00", "14:00", 1750.0, 5, 5, 757.0),
        TrainRecord(12608, "Brindavan Express", "MAS", "SBC", "07:15", "13:00", 550.0, 5, 5, 360.0)
    ]

    # ------------------------------------------------------------
    # 1. MERGE SORT: Sort All Trains by Train Number with Trace & Diagram
    # ------------------------------------------------------------
    print("\n--- 1. MERGE SORT: Sorting All Trains by Train Number (Step-by-Step) ---")
    print("Unsorted Input Trains:")
    for t in trains:
        print(f"  Train #{t.number} — {t.name}")

    merge_res = merge_sort_with_steps(trains, key_fn=lambda x: x.number)

    # Render Visual ASCII Diagram for Merge Sort
    print("\n" + render_merge_sort_diagram(merge_res))

    print("\nFinal Sorted Trains by Train Number (Ascending):")
    for t in merge_res["sortedTrains"]:
        print(f"  Train #{t.number} — {t.name} ({t.source} -> {t.destination})")

    # ------------------------------------------------------------
    # 2. BINARY SEARCH BY TRAIN NUMBER
    # ------------------------------------------------------------
    print("\n--- 2. BINARY SEARCH: Search by Train Number (Step-by-Step O(log n)) ---")
    search_numbers = [12431, 12001, 99999]

    for num in search_numbers:
        print(f"\nSearching for Train Number: #{num} using Binary Search...")
        bin_num_res = binary_search_by_number(trains, num)

        # Render Visual Pointer Diagram for Binary Search
        print(render_binary_search_diagram(bin_num_res))

        if bin_num_res["result"]:
            found = bin_num_res["result"]
            print(f"  => SUCCESS: Found Train #{found.number} ('{found.name}') in {bin_num_res['steps']} step(s)!")
        else:
            print(f"  => RESULT: Train #{num} NOT found after {bin_num_res['steps']} step(s).")

    # ------------------------------------------------------------
    # 3. PRIORITY-BASED PROCESSING (MIN-HEAP PRIORITY QUEUE)
    # ------------------------------------------------------------
    print("\n--- 3. PRIORITY-BASED PROCESSING: Min-Heap Dispatching ---")
    processor = PriorityProcessor()
    now = time.time()

    passengers = [
        ("P101", "General Passenger A", 5),
        ("P102", "Senior Citizen B", 2),
        ("P103", "VIP / Emergency Doctor C", 1),
        ("P104", "Defense Officer D", 3),
        ("P105", "Tatkal Traveller E", 4)
    ]

    print("Enqueueing Passengers with Priority Levels (1=Highest -> 5=Lowest):")
    for p_id, p_name, prio in passengers:
        item = processor.enqueue(p_id, p_name, prio, now)
        label = PRIORITY_LABELS.get(prio, f"Priority {prio}")
        print(f"  + Enqueued [{label}] {p_name} (ID: {p_id}, Priority Code: {prio})")

    # Render Visual Binary Tree Diagram for Min-Heap Priority Queue
    print("\n" + render_min_heap_diagram(processor.heap))

    print(f"\nCurrent Heap Queue Size: {processor.heap.size}")
    print("\nExecuting Priority-Based Dispatch (Highest Priority First):")
    dispatch_res = processor.process_all_priority_batch()

    for item_step in dispatch_res["dispatchOrder"]:
        p = item_step["passenger"]
        print(f"  [Step {item_step['step']}] Dispatched: Priority Level {p['priority']} ({item_step['priorityLabel']}) -> Passenger: {p['name']} (ID: {p['id']})")

    print("\n" + "=" * 70 + "\n")

if __name__ == "__main__":
    run_phase3()
