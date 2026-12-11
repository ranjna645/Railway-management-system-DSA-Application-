# Smart Railway Management System (SRMS) — DSA Implementation Phases

This directory contains standalone, pure Data Structures and Algorithms implementations organized across four development phases of the **Smart Railway Management System (SRMS)** project.

Each phase directory contains:
- Complete, dependency-free implementations in both **JavaScript (Node.js)** and **TypeScript**.
- An interactive, runnable **terminal demo script (`phaseX_demo.js`)**.
- A comprehensive **`README.md`** detailing the theoretical concepts, algorithmic complexity (Big-O), and railway domain use-cases.

---

## Phases Directory Structure

```
phases/
├── run_all_phases.js                 # Master test suite runner for all 4 phases
├── README.md                         # Master documentation (this file)
│
├── phase_1/                          # PHASE 1: Core Data Handling
│   ├── LinkedList.js / .ts           # Dynamic passenger manifest
│   ├── Stack.js / .ts                # LIFO undo operations
│   ├── Queue.js / .ts                # FIFO ticket waitlist
│   ├── PostfixCalculator.js / .ts    # Infix-to-postfix & fare calculation stack
│   ├── DiscountCalc.js / .ts         # Recursion vs Iteration slab comparison
│   ├── phase1_demo.js                # Terminal execution demo
│   └── README.md                     # Phase 1 documentation & complexity analysis
│
├── phase_2/                          # PHASE 2: Structured & Network Data
│   ├── BinaryTree.js / .ts           # Zone -> Division -> Station hierarchy
│   ├── BinarySearchTree.js / .ts     # O(log n) train number indexing
│   ├── Graph.js / .ts                # Railway network topology (Adjacency List)
│   ├── phase2_demo.js                # Terminal execution demo (BFS/DFS)
│   └── README.md                     # Phase 2 documentation & complexity analysis
│
├── phase_3/                          # PHASE 3: Searching, Sorting, Priority & Fleet Analytics
│   ├── Analytics.py                  # Train fleet data analytics & multi-dimensional filtering
│   ├── Searching.py                  # Linear search vs Binary search (Number & Name)
│   ├── Sorting.py                    # Merge Sort (with step trace), Quick Sort & Insertion Sort
│   ├── MinHeap.py                    # Min-Heap priority queue for waitlist dispatching
│   ├── phase3_demo.py                # Terminal execution demo with ASCII diagrams
│   └── README.md                     # Phase 3 documentation & complexity analysis
│
└── phase_4/                          # PHASE 4: Pure Greedy Algorithm Optimization (CLO2)
    ├── GreedyScheduler.py            # Greedy Activity Selection, Interval Partitioning & Fractional Knapsack
    ├── phase4_demo.py                # Terminal execution demo with step-by-step trace & ASCII schedule diagram
    └── README.md                     # Phase 4 documentation & complexity analysis
```

---

## Quick Execution Guide

### Run All Phases Consecutively
```bash
node phases/run_all_phases.js
```

### Run Individual Phase Demos
```bash
# Phase 1
node phases/phase_1/phase1_demo.js

# Phase 2
node phases/phase_2/phase2_demo.js

# Phase 3
node phases/phase_3/phase3_demo.js

# Phase 4
node phases/phase_4/phase4_demo.js
```
