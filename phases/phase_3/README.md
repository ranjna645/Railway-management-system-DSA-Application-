# Phase 3: Searching, Sorting & Priority Processing

## Overview
Phase 3 focuses on algorithmic efficiency comparisons for searching train records, sorting schedules, and priority-based processing:
- **Merge Sort (Train Numbers)**: Divide-and-Conquer Merge Sort ($O(n \log n)$ time, $O(n)$ space) sorting all trains by 5-digit train number with complete step-by-step execution trace (divide subarrays and merge results).
- **Binary Search by Train Number**: $O(\log n)$ search on train numbers pre-sorted in ascending order, discarding half the search space in every decision step with LOW, MID, HIGH pointer trace.
- **Priority-Based Processing**: **Min-Heap Priority Queue** ($O(1)$ peek, $O(\log n)$ push/pop) processing ticket requests and waitlists in strict priority order (1=VIP/Emergency, 2=Senior Citizen/Divyangjan, 3=Defense Personnel, 4=Tatkal/Premium, 5=General Public).
- **Search & Sort Benchmarks**: Linear Search ($O(n)$ string scan) vs Binary Search ($O(\log n)$ numeric search), Quick Sort ($O(n \log n)$ average) and Insertion Sort ($O(n)$ adaptive).

---

## Data Structures & Complexity Analysis

| Algorithm / Structure | Operation | Best Case | Average Case | Worst Case | Space Complexity | Real-World Application |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Merge Sort** | Train Number Sorting | $O(n \log n)$ | $O(n \log n)$ | $O(n \log n)$ | $O(n)$ | Stable sorting of train catalog by 5-digit train number with step trace |
| **Binary Search (Number)** | Train Number Search | $O(1)$ | $O(\log n)$ | $O(\log n)$ | $O(1)$ | Instant lookup by 5-digit train number with pointer trace |
| **Binary Search (Num)** | Number Lookup | $O(1)$ | $O(\log n)$ | $O(\log n)$ | $O(1)$ | Instant lookup by 5-digit train number |
| **Priority Processing** | Min-Heap Dispatch | $O(1)$ peek | $O(\log n)$ | $O(\log n)$ | $O(n)$ | Priority-based ticket confirmation for VIPs, medical emergency, seniors, defense |
| **Linear Search** | Partial Scan | $O(1)$ | $O(n)$ | $O(n)$ | $O(1)$ | Unsorted substring scan |
| **Quick Sort** | Fare / Time Ranking | $O(n \log n)$ | $O(n \log n)$ | $O(n^2)$ | $O(\log n)$ | Multidimensional schedule ranking |

---

## File Manifest
- `Sorting.py`: Merge Sort (with step trace), Quick Sort, and Insertion Sort implementations.
- `Searching.py`: Linear Search, Binary Search by Train Number, and Binary Search by Train Name.
- `MinHeap.py`: Min-Heap priority queue and `PriorityProcessor` class for priority-based dispatching.
- `phase3_demo.py`: Interactive Python terminal demo script.

---

## How to Run

```bash
# Run Phase 3 terminal demo
python phases/phase_3/phase3_demo.py

# Or run master test suite across all 4 phases
python phases/run_all_phases.py
```
