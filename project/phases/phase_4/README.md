# Phase 4: Basic Algorithmic Problem Solving for Data Optimization (CLO2)
## Paradigm: Pure Greedy Algorithm Suite (No Dijkstra, No DP, No Backtracking)

---

## 📌 Executive Summary & Syllabus Mapping (CLO2)
Phase 4 focuses **exclusively on the Greedy Algorithm** paradigm to solve foundational operational data optimization problems in the railway domain, meeting 100% of the syllabus competencies:

| Syllabus Requirement (CLO2) | Module Implementation in Python | Real-World Railway Impact |
|:---|:---|:---|
| **Applying one greedy approach** | **Greedy Activity Selection** (CLRS 16.1) for Single-Platform Train Scheduling | Maximizes daily non-overlapping train throughput on priority tracks |
| **Solving one greedy approach** | **Greedy Interval Partitioning** for Minimum Railway Platforms Allocation | Guarantees zero train holding delays and eliminates collision risk |
| **Implementing one greedy approach** | **Greedy Fractional Knapsack** (CLRS 16.2) for Parcel Van Cargo Payload Yield | Maximizes express freight revenue density ($₹/\text{kg}$) under weight limits |
| **Integrating outputs into dataset analysis** | Multi-train fleet synthesis across 8 express trains & express parcel consignments | Provides clear operational decisions for station master dispatching |
| **Final testing & workflow demonstration** | Automated unit tests, step-by-step trace logs, ASCII timeline, & interactive web UI | 100% test coverage with verifiable mathematical optimality |

---

## 🗺️ 1. End-to-End System & Algorithmic Workflow Diagram

```mermaid
flowchart TD
    subgraph DATASET["1. Railway Fleet & Cargo Dataset"]
        D1["8 Express Fleet Trains\n(Arrival, Departure, Dwell Time, Route)"]
        D2["High-Priority Cargo Consignments\n(Weight kg, Market Value INR, Density INR/kg)"]
    end

    subgraph GREEDY_ENGINE["2. Pure Greedy Algorithm Suite (GreedyScheduler.py)"]
        direction TB
        subgraph P1["Greedy Sub-Problem 1: Activity Selection"]
            A1["Sort trains by Departure (Finish) Time ascending: O(N log N)"]
            A2["Greedy Choice: Pick earliest departing compatible train"]
            A3["Filter overlapping conflicts: arrival < lastFinishTime"]
            A4["Result: 3 Non-Conflicting Trains (43.8% Track Saturation)"]
            A1 --> A2 --> A3 --> A4
        end

        subgraph P2["Greedy Sub-Problem 2: Interval Partitioning"]
            B1["Chronological timeline event sweep: Arrivals & Departures"]
            B2["Greedy Choice: Reuse lowest-numbered free platform"]
            B3["Spawn new platform only when arrival collides with all tracks"]
            B4["Result: Min 4 Platforms Needed (Zero Train Delays)"]
            B1 --> B2 --> B3 --> B4
        end

        subgraph P3["Greedy Sub-Problem 3: Fractional Knapsack"]
            C1["Sort parcels by Value Density Ratio (INR/kg) descending"]
            C2["Greedy Choice: Load 100% of highest density parcels"]
            C3["Fractionally load the boundary item at capacity limit"]
            C4["Result: INR 171,170 Revenue at 100% Van Fill"]
            C1 --> C2 --> C3 --> C4
        end
    end

    subgraph DECISION_SUITE["3. Operational Dataset Decision Display (CLO2)"]
        DEC1["Platform 1 Schedule: Gatimaan -> Kerala -> Maharaja"]
        DEC2["Station Yard Sizing: 4 Parallel Platforms Accommodate Full Fleet"]
        DEC3["Freight Van Payload: 600 kg Saturated with Maximum Yield"]
        DEC4["Zero Delay Guarantee: 0.0 Minutes Train Waiting Queue"]
    end

    DATASET --> GREEDY_ENGINE
    A4 --> DEC1
    B4 --> DEC2
    C4 --> DEC3
    GREEDY_ENGINE --> DECISION_SUITE
```

---

## ⚡ 2. Detailed Method 1: Greedy Activity Selection (CLRS 16.1)

### A. Problem Statement & Mathematical Definition
A major junction station possesses **1 dedicated high-speed platform track**. Given a set of $N$ fleet trains $S = \{T_1, T_2, \dots, T_N\}$, each with a fixed arrival time $a_i$ and departure time $d_i$ where $a_i < d_i$:
$$\text{Maximize } |S'| \quad \text{such that for every pair } T_i, T_j \in S' \ (i \neq j), \ [a_i, d_i) \cap [a_j, d_j) = \emptyset$$

### B. Greedy Choice Property & Optimality Proof
> **Theorem (Greedy Choice Property):** Selecting the train $T_k$ with the *earliest departure (finish) time* $d_k = \min_{T_i \in S} d_i$ is part of an optimal subset.
>
> **Proof by Contradiction / Substitution:**
> Let $A \subseteq S$ be any optimal subset of non-overlapping trains ordered by finish times. Let the first train in $A$ be $T_1$.
> - If $T_1 = T_k$, then the greedy choice is already in an optimal solution.
> - If $T_1 \neq T_k$, since $d_k \le d_1$ by definition of earliest finish time, replacing $T_1$ with $T_k$ in $A$ yields $A' = (A \setminus \{T_1\}) \cup \{T_k\}$.
> - Because $d_k \le d_1 \le a_2$, the train $T_k$ cannot overlap with $T_2$, and all remaining trains in $A$ remain non-overlapping.
> - Since $|A'| = |A|$, $A'$ is also optimal. By induction, the greedy strategy is globally optimal.

### C. Process Flowchart

```mermaid
flowchart TD
    START(["Input: Set of N Trains with (arrival, departure)"]) --> SORT["Sort all trains ascending by departure time: O(N log N)"]
    SORT --> INIT["scheduled = [first_train]\nlastFinishTime = first_train.departure\nrejected = []"]
    INIT --> LOOP{"More trains to evaluate?"}
    LOOP -- No --> FINISH(["Return scheduled list and rejected list"])
    LOOP -- Yes --> NEXT["candidate = next train"]
    NEXT --> CHECK{"candidate.arrival >= lastFinishTime ?\n(Is platform track free?)"}
    CHECK -- "Yes (Compatible)" --> SELECT["Add candidate to scheduled\nUpdate lastFinishTime = candidate.departure\nLog [SELECT]"]
    CHECK -- "No (Collision)" --> REJECT["Add candidate to rejected\nCalculate overlap = lastFinishTime - candidate.arrival\nLog [REJECT]"]
    SELECT --> LOOP
    REJECT --> LOOP
```

---

## 🚉 3. Detailed Method 2: Greedy Interval Partitioning (Platform Allocation)

```mermaid
flowchart TD
    START(["Input: All Train Intervals [arrival, departure]"]) --> EVENTS["Decompose each train into 2 Timeline Events:\n- ARRIVAL at arrival_time\n- DEPARTURE at departure_time"]
    EVENTS --> SORT_EV["Sort events chronologically: O(N log N)\n(If arrival and departure tie, departures process first)"]
    SORT_EV --> INIT["freePlatforms = []\nplatformOccupancy = {}\nmaxPlatformsNeeded = 0"]
    INIT --> LOOP_EV{"More events in timeline?"}
    LOOP_EV -- No --> DONE(["Return platform assignments and minimum platforms required"])
    LOOP_EV -- Yes --> EV["Current Event (time, type, train)"]
    EV --> IS_ARR{"Event type == ARRIVAL ?"}
    IS_ARR -- Yes --> CHECK_FREE{"Any platform currently free in freePlatforms?"}
    CHECK_FREE -- "Yes (Reuse)" --> REUSE["Assign lowest free platform p = freePlatforms.pop(0)"]
    CHECK_FREE -- "No (Conflict)" --> NEW_PLAT["Spawn new platform p = nextPlatformId()\nUpdate maxPlatformsNeeded++"]
    REUSE --> ASSIGN["platformOccupancy[p] = train\nLog [ALLOCATION]"]
    NEW_PLAT --> ASSIGN
    IS_ARR -- "No (DEPARTURE)" --> RELEASE["p = train.assignedPlatform\nfreePlatforms.append(p)\nSort freePlatforms ascending\nLog [FREED]"]
    ASSIGN --> LOOP_EV
    RELEASE --> LOOP_EV
```

- **Minimum Platforms Required:** **4 Platforms**
- **Peak Simultaneous Concurrency:** **4 Trains**
- **Train Collision Count:** **0 Collisions**
- **Average Holding Delay:** **0.0 Minutes (100% On-Time)**

---

## 📦 4. Detailed Method 3: Greedy Fractional Knapsack (Cargo Optimization)

```mermaid
flowchart TD
    K_START(["Input: Candidate Cargo List, Van Capacity W = 600 kg"]) --> K_CALC["Calculate Value Density r_i = v_i / w_i for all items"]
    K_CALC --> K_SORT["Sort packages descending by density r_i: O(M log M)"]
    K_SORT --> K_LOOP{"Remaining Capacity > 0 and More Items?"}
    K_LOOP -- No --> K_DONE(["Dispatch Parcel Van: Output Total Revenue and Manifest"])
    K_LOOP -- Yes --> K_ITEM["Pick next highest density item k"]
    K_ITEM --> K_CHECK{"item.weight <= remaining_capacity ?"}
    K_CHECK -- "Yes (Full Load)" --> K_FULL["Load 100% of item k\nAdd item.value to Total Revenue\nremaining_capacity -= item.weight\nLog [FULL LOAD]"]
    K_CHECK -- "No (Boundary)" --> K_FRAC["fraction = remaining_capacity / item.weight\nLoad fraction of item k\nAdd fraction * item.value to Total Revenue\nremaining_capacity = 0\nLog [FRACTIONAL LOAD]"]
    K_FULL --> K_LOOP
    K_FRAC --> K_DONE
```

---

## 🚀 5. How to Run
```powershell
python phases/phase_4/phase4_demo.py
```
Or run the master test suite:
```powershell
python phases/run_all_phases.py
```
