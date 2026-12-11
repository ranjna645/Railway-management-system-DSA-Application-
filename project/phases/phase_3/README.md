# Phase 3: Searching, Sorting, Priority Processing & Fleet Analytics Dashboard

## Overview
Phase 3 combines core algorithmic data structures with an interactive **Train Fleet Intelligence & Data Analytics Dashboard**:

### 1. Algorithmic Concepts (Foundational Data Structures)
- **Merge Sort (Train Numbers)**: Divide-and-Conquer Merge Sort ($O(n \log n)$ time, $O(n)$ space) sorting all trains by 5-digit train number with complete step-by-step execution trace (divide subarrays and merge results).
- **Binary Search by Train Number**: $O(\log n)$ search on train numbers pre-sorted in ascending order, discarding half the search space in every decision step with LOW, MID, HIGH pointer trace.
- **Binary Search by Train Name**: $O(\log n)$ alphabetical search on train names with pointer tracking.
- **Priority-Based Processing**: **Min-Heap Priority Queue** ($O(1)$ peek, $O(\log n)$ push/pop) processing ticket requests and waitlists in strict priority order (1=VIP/Emergency, 2=Senior Citizen/Divyangjan, 3=Defense Personnel, 4=Tatkal/Premium, 5=General Public).
- **Search & Sort Benchmarks**: Linear Search ($O(n)$ string scan) vs Binary Search ($O(\log n)$ numeric search), Quick Sort ($O(n \log n)$ average) and Insertion Sort ($O(n)$ adaptive).

### 2. Fleet Analytics & Visualization Dashboard
- **Executive KPI Cards**: Real-time fleet metrics including Active Fleet Size, Total Network Span (km), Average Base Fare (₹), Fare-per-km Efficiency Index (₹/km), Network Capacity & Occupancy %, and Priority Queue pressure.
- **Interactive Visualizations**:
  - *Fare vs Distance Efficiency Matrix*: Identifies economical vs premium routes.
  - *Train Category & Speed Class Distribution*: Visual doughnut/polar distribution across Rajdhani, Shatabdi, Vande Bharat, Garib Rath, and Superfast express trains.
  - *Seat Occupancy & Capacity Utilization*: Visual progress meters comparing Booked vs Available seats per train.
  - *Station Network Traffic Hubs*: Radar and bar analysis of origin departures and destination arrivals.
- **Multi-Dimensional Query & Filtering Engine**:
  - Instant universal text search (train number, name, origin, destination).
  - Source station and destination station dropdown filters.
  - Train category and speed tier filters.
  - Base fare and route distance dual range sliders with dynamic updates.
  - Seat availability status filter (High Availability >20 seats, Limited <=20 seats, Full).
  - Multi-attribute dynamic sorting (by number, alphabetical name, fare ascending/descending, distance, rate per km, occupancy %).
  - Quick preset buttons (*All Fleet*, *Express / Superfast*, *Budget Routes < ₹1500*, *Long Haul > 1000km*, *High Occupancy > 75%*).

---

## Data Structures & Complexity Analysis

| Algorithm / Structure | Operation | Best Case | Average Case | Worst Case | Space Complexity | Real-World Application |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Merge Sort** | Train Number Sorting | $O(n \log n)$ | $O(n \log n)$ | $O(n \log n)$ | $O(n)$ | Stable sorting of train catalog by 5-digit train number with step trace |
| **Binary Search (Number)** | Train Number Search | $O(1)$ | $O(\log n)$ | $O(\log n)$ | $O(1)$ | Instant lookup by 5-digit train number with pointer trace |
| **Binary Search (Name)** | Train Name Search | $O(1)$ | $O(\log n)$ | $O(\log n)$ | $O(1)$ | Instant alphabetical lookup by train name |
| **Priority Processing** | Min-Heap Dispatch | $O(1)$ peek | $O(\log n)$ | $O(\log n)$ | $O(n)$ | Priority-based ticket confirmation for VIPs, medical emergency, seniors, defense |
| **Linear Search** | Partial Scan | $O(1)$ | $O(n)$ | $O(n)$ | $O(1)$ | Unsorted substring scan |
| **Quick Sort** | Fare / Time Ranking | $O(n \log n)$ | $O(n \log n)$ | $O(n^2)$ | $O(\log n)$ | Multidimensional schedule ranking |
| **Fleet Analytics Engine** | Statistical Aggregation | $O(n)$ | $O(n)$ | $O(n)$ | $O(n)$ | Summary KPI generation, fare distribution, and occupancy tracking |
| **Multi-Filter Engine** | Parameter Filtering | $O(n)$ | $O(n)$ | $O(n \log n)$ (with sort) | $O(n)$ | Real-time interactive fleet filtering and exploration |

---

## File Manifest
- `Analytics.py`: Train fleet statistical analysis, multi-dimensional filtering, and algorithmic benchmarking engine.
- `Sorting.py`: Merge Sort (with step trace), Quick Sort, and Insertion Sort implementations.
- `Searching.py`: Linear Search, Binary Search by Train Number, and Binary Search by Train Name.
- `MinHeap.py`: Min-Heap priority queue and `PriorityProcessor` class for priority-based dispatching.
- `phase3_demo.py`: Interactive Python terminal demo script showcasing concepts, ASCII diagrams, analytics report, and benchmarks.

---

## How to Run

```bash
# Run Phase 3 terminal demo
python project/phases/phase_3/phase3_demo.py

# Or run master test suite across all 4 phases
python project/phases/run_all_phases.py

# Or launch the Web Dashboard
python project/app.py
```
