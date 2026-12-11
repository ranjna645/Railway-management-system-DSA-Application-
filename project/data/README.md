# Smart Railway Management System (SRMS) — Complete Datasets

This directory contains the central data files and seeds powering all phases of the Smart Railway Management System.

---

## 📁 File Manifest

| File | Format | Purpose | Description |
| :--- | :--- | :--- | :--- |
| `phase4_dataset.py` | Python Module | Phase 4 (CLO2) | Graph topology (15 junctions, 20 corridors), 8 parcel van consignments (0/1 Knapsack DP), 24-berth AC coach metadata & preset groups (Backtracking). |
| `phase4_dataset.json` | JSON | Phase 4 Web API | Serializable payload for `/api/phase4/dataset` endpoint. |
| `phase4_stations.csv` | CSV | Phase 4 Reference | 15 railway junctions with station codes, city, railway zone, and platform counts. |
| `phase4_routes.csv` | CSV | Phase 4 Reference | 20 inter-city track corridors with distance (km), base fare (₹), and transit hours. |
| `phase4_cargo.csv` | CSV | Phase 4 Reference | 8 express freight consignments with weight (kg) and revenue value (₹). |
| `phase3_dataset.py` | Python Module | Phase 3 (DSA) | The 8-train fleet records (`TrainRecord`), 10 multi-tier priority waitlist passengers, Min-Heap items, and Merge Sort/Binary Search scenarios. |
| `phase3_dataset.json` | JSON | Phase 3 Web API | Serializable payload for `/api/phase3/analytics` and `/api/phase3/filter`. |
| `phase3_trains.csv` | CSV | Phase 3 Reference | 8 trains with fare, distance, occupancy rate, and speed category. |
| `phase3_priority_waitlist.csv` | CSV | Phase 3 Reference | 10 priority passengers across all 5 Min-Heap priority levels. |
| `seedData.py` | Python Module | System Seeder | Central seed module integrating train fleet, station hierarchy tree, and graph edges into `SRMSEngine`. |

---

## 🚆 The 8 Train Fleet (`PHASE3_TRAINS`)

| Train # | Train Name | Category | Route | Timing | Fare (₹) | Dist (km) | Seats (Avail/Total) | Occupancy |
| :---: | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **12001** | Shatabdi Express | Shatabdi Express | New Delhi ➔ Bhopal | 06:00 – 14:00 | ₹1,250 | 705 km | 42 / 50 | 16.0% |
| **12007** | Gatimaan Express | Gatimaan Superfast | Nizamuddin ➔ Agra Cantt | 08:10 – 09:50 | ₹750 | 188 km | 35 / 40 | 12.5% |
| **12259** | Garib Rath Express | Garib Rath Express | Sealdah ➔ New Delhi | 20:00 – 12:30 | ₹850 | 1,450 km | 15 / 60 | 75.0% |
| **12424** | Vande Bharat Express | Vande Bharat Express | New Delhi ➔ Varanasi | 06:00 – 14:00 | ₹1,750 | 757 km | 0 / 45 | 100.0% |
| **12431** | Rajdhani Express | Rajdhani Express | Thiruvananthapuram ➔ Nizamuddin | 19:15 – 12:35 | ₹3,400 | 2,848 km | 50 / 60 | 16.7% |
| **12608** | Brindavan Express | Express Superfast | Chennai ➔ Bengaluru | 07:15 – 13:00 | ₹550 | 360 km | 10 / 48 | 79.2% |
| **12626** | Kerala Express | Express Superfast | New Delhi ➔ Thiruvananthapuram | 11:25 – 05:30 | ₹3,100 | 3,050 km | 40 / 65 | 38.5% |
| **12951** | Mumbai Rajdhani | Rajdhani Express | Mumbai Central ➔ New Delhi | 17:00 – 08:32 | ₹2,400 | 1,384 km | 5 / 60 | 91.7% |

---

## 🧭 Phase 4 Railway Network & Optimization Suite

- **15 Junctions**: `NDLS`, `CNB`, `PRYJ`, `DDU`, `PNBE`, `SDAH`, `AGC`, `GWL`, `BPL`, `NGP`, `MAS`, `SBC`, `TVC`, `BRC`, `BCT`
- **20 Corridors**: Fully connected non-negative weighted graph for Dijkstra shortest path and least-fare calculations.
- **Cargo Knapsack (DP)**: 8 packages optimized under parcel van capacity limit (e.g. 600 kg) yielding up to ₹165,000 in revenue.
- **Coach Berth Allocation (Backtracking)**: 24 berths in 3 bays enforcing contiguity and senior citizen lower berth constraints.
