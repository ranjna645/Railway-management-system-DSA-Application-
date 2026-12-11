# Smart Railway Management System (SRMS) — Python Edition

An end-to-end **Data Structures & Algorithms (DSA)** academic project implemented in **Python** that models, optimizes, and simulates core railway operations:
- Ticket reservation and waitlist handling
- Station administrative hierarchy and network reachability
- Train search, schedule ranking, and multi-tier priority dispatch
- Algorithmic shortest route finding, multi-stop planning, and contiguous group seat allocation

The repository is structured into two main parts:
1. **`phases/`**: Standalone pure Data Structure & Algorithm Python modules with runnable terminal scripts for all 4 project phases.
2. **`project/`**: An interactive, visual Python (Flask) web dashboard demonstrating all algorithms in real time.

---

## Project Structure

```
train management system/
│
├── phases/                           # Standalone DSA Code in Python
│   ├── run_all_phases.py             # Master Python terminal runner for all 4 phases
│   ├── README.md                     # Overview of all 4 phases & theoretical concepts
│   │
│   ├── phase_1/                      # Phase 1: Core Data Handling
│   │   ├── LinkedList.py             # Dynamic passenger manifest
│   │   ├── Stack.py                  # LIFO undo operations
│   │   ├── Queue.py                  # FIFO ticket waitlist
│   │   ├── PostfixCalculator.py      # Fare calculation stack
│   │   ├── DiscountCalc.py           # Recursion vs Iteration slab analysis
│   │   └── phase1_demo.py            # Terminal demo
│   │
│   ├── phase_2/                      # Phase 2: Structured & Network Data
│   │   ├── BinaryTree.py             # Zone -> Division -> Station hierarchy
│   │   ├── BinarySearchTree.py       # O(log n) train number indexing
│   │   ├── Graph.py                  # Railway network topology (Adjacency List)
│   │   └── phase2_demo.py            # Terminal demo (BFS & DFS)
│   │
│   ├── phase_3/                      # Phase 3: Searching, Sorting & Priority
│   │   ├── Searching.py              # Linear Search vs Binary Search
│   │   ├── Sorting.py                # Quick Sort & Insertion Sort
│   │   ├── MinHeap.py                # Min-Heap priority queue for waitlist
│   │   └── phase3_demo.py            # Terminal demo
│   │
│   └── phase_4/                      # Phase 4: Pure Greedy Algorithm Optimization (CLO2)
│       ├── GreedyScheduler.py        # Greedy Activity Selection, Interval Partitioning & Fractional Knapsack
│       └── phase4_demo.py            # Terminal demo with step-by-step trace & ASCII schedule diagram
│
└── project/                          # Interactive Python Web Dashboard (Flask)
    ├── app.py                        # Flask Web Application Server
    ├── engine/                       # SRMSEngine.py unifying all phase structures
    ├── structures/                   # Core Python data structures for the web UI
    ├── data/                         # seedData.py
    ├── templates/                    # Interactive web visualizer UI
    ├── static/                       # Index CSS stylesheet
    └── requirements.txt
```

---

## 4 Development Phases Summary

| Phase | Core Concepts | Data Structures & Algorithms | Real-World Application |
| :--- | :--- | :--- | :--- |
| **Phase 1** | Core Data Handling | Linked List, Stack, Queue, Shunting-Yard, Recursion | Passenger manifest, booking undo, FIFO waitlist, postfix fare rules |
| **Phase 2** | Hierarchical & Network Data | Binary Tree, Binary Search Tree (BST), Graph (Adj List), BFS, DFS | Zone/Division structure, train number lookup, track topology & connectivity |
| **Phase 3** | Search, Sort & Priority | Linear Search, Binary Search, Quick Sort, Insertion Sort, Min-Heap | Substring search, schedule ranking, priority waitlist dispatch |
| **Phase 4** | Pure Greedy Optimization (CLO2) | Greedy Activity Selection (CLRS 16.1), Interval Partitioning, Fractional Knapsack | Single-platform scheduling, minimum platforms allocation, cargo payload yield |

---

## How to Run

### 1. Terminal Phase Demonstrations (Python)
Run all phase test suites in the terminal:
```bash
python phases/run_all_phases.py
```

Or run any specific phase:
```bash
python phases/phase_1/phase1_demo.py
python phases/phase_2/phase2_demo.py
python phases/phase_3/phase3_demo.py
python phases/phase_4/phase4_demo.py
```

### 2. Interactive Web Dashboard (Python Flask)
```bash
cd project
pip install -r requirements.txt
python app.py
```
Open your browser at `http://127.0.0.1:5000` to explore the interactive visual interface.
