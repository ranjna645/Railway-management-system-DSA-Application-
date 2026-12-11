# ============================================================
# PHASE 4 DATASET: Algorithmic Optimization & Decision Suite (CLO2)
# ============================================================
# Powers:
# 1. Greedy (Dijkstra's Shortest Path & Least Fare Route)
# 2. Dynamic Programming (Constrained Multi-Stop Layover & 0/1 Cargo Knapsack)
# 3. Backtracking (Coach Berth Contiguity & Senior Citizen Constraint Satisfaction)
# ============================================================

from typing import Dict, List, Any, Optional

# --- 1. Comprehensive 15-Junction Station Directory ---
STATION_DIRECTORY: Dict[str, Dict[str, Any]] = {
    "NDLS": {"code": "NDLS", "name": "New Delhi", "city": "New Delhi", "zone": "Northern Railway", "platforms": 16},
    "CNB":  {"code": "CNB", "name": "Kanpur Central", "city": "Kanpur", "zone": "North Central Railway", "platforms": 10},
    "PRYJ": {"code": "PRYJ", "name": "Prayagraj Junction", "city": "Prayagraj", "zone": "North Central Railway", "platforms": 10},
    "DDU":  {"code": "DDU", "name": "Pt. Deen Dayal Upadhyaya", "city": "Mughalsarai", "zone": "East Central Railway", "platforms": 8},
    "PNBE": {"code": "PNBE", "name": "Patna Junction", "city": "Patna", "zone": "East Central Railway", "platforms": 10},
    "SDAH": {"code": "SDAH", "name": "Sealdah", "city": "Kolkata", "zone": "Eastern Railway", "platforms": 21},
    "AGC":  {"code": "AGC", "name": "Agra Cantt", "city": "Agra", "zone": "North Central Railway", "platforms": 6},
    "GWL":  {"code": "GWL", "name": "Gwalior Junction", "city": "Gwalior", "zone": "North Central Railway", "platforms": 5},
    "BPL":  {"code": "BPL", "name": "Bhopal Junction", "city": "Bhopal", "zone": "West Central Railway", "platforms": 6},
    "NGP":  {"code": "NGP", "name": "Nagpur Junction", "city": "Nagpur", "zone": "Central Railway", "platforms": 8},
    "MAS":  {"code": "MAS", "name": "Chennai Central", "city": "Chennai", "zone": "Southern Railway", "platforms": 15},
    "SBC":  {"code": "SBC", "name": "KSR Bengaluru", "city": "Bengaluru", "zone": "South Western Railway", "platforms": 10},
    "TVC":  {"code": "TVC", "name": "Thiruvananthapuram Central", "city": "Thiruvananthapuram", "zone": "Southern Railway", "platforms": 5},
    "BRC":  {"code": "BRC", "name": "Vadodara Junction", "city": "Vadodara", "zone": "Western Railway", "platforms": 7},
    "BCT":  {"code": "BCT", "name": "Mumbai Central", "city": "Mumbai", "zone": "Western Railway", "platforms": 5}
}

# --- 2. Railway Track Topology (20 Major Inter-City Corridors) ---
# Format: (Origin_Code, Destination_Code, Distance_Km, Base_Fare_INR, Travel_Hours)
NETWORK_EDGES: List[tuple] = [
    ("NDLS", "CNB", 440.0, 550.0, 5.0),
    ("CNB", "PRYJ", 195.0, 280.0, 2.5),
    ("PRYJ", "DDU", 150.0, 220.0, 2.0),
    ("DDU", "PNBE", 210.0, 310.0, 3.0),
    ("PNBE", "SDAH", 540.0, 720.0, 8.0),
    ("NDLS", "AGC", 195.0, 250.0, 2.0),
    ("AGC", "GWL", 118.0, 160.0, 1.5),
    ("GWL", "BPL", 398.0, 480.0, 5.5),
    ("BPL", "NGP", 390.0, 450.0, 6.0),
    ("NGP", "MAS", 1090.0, 1350.0, 17.0),
    ("MAS", "SBC", 360.0, 550.0, 5.0),
    ("MAS", "TVC", 890.0, 1150.0, 14.0),
    ("SBC", "TVC", 730.0, 950.0, 12.0),
    ("NDLS", "BRC", 990.0, 1280.0, 12.0),
    ("BRC", "BCT", 392.0, 520.0, 5.0),
    ("BPL", "BRC", 520.0, 680.0, 7.5),
    ("CNB", "BPL", 510.0, 640.0, 8.0),
    ("NGP", "BCT", 840.0, 1080.0, 13.0),
    ("DDU", "SDAH", 680.0, 890.0, 10.0),
    ("NDLS", "BPL", 705.0, 920.0, 8.5)
]

# --- 3. Parcel Van Cargo Consignments (0/1 Knapsack DP) ---
# High-priority express consignments with discrete weight (kg) and revenue value (INR)
CARGO_CONSIGNMENTS: List[Dict[str, Any]] = [
    {"id": "PKG-01", "name": "Life-Saving Vaccines", "category": "Medical Priority", "weight": 80,  "value": 24000},
    {"id": "PKG-02", "name": "Perishable Produce",   "category": "Perishable Goods", "weight": 140, "value": 18000},
    {"id": "PKG-03", "name": "Semiconductor Parts", "category": "Tech Components",  "weight": 60,  "value": 32000},
    {"id": "PKG-04", "name": "Defense Relays",       "category": "Defense Cargo",    "weight": 110, "value": 38000},
    {"id": "PKG-05", "name": "E-Commerce Air Cargo", "category": "Express Delivery", "weight": 220, "value": 26000},
    {"id": "PKG-06", "name": "Security Documents",   "category": "Classified Vault", "weight": 40,  "value": 15000},
    {"id": "PKG-07", "name": "Specialty Garments",   "category": "Commercial Cargo", "weight": 180, "value": 16000},
    {"id": "PKG-08", "name": "Cryogenic Samples",    "category": "Cold Chain Bio",   "weight": 50,  "value": 30000}
]

# --- 4. Coach Berth Architecture (24 Berths, 3 Bays of 8) ---
TOTAL_COACH_SEATS: int = 24

def get_berth_type(seat_num: int) -> str:
    """Computes Indian Railways standard 8-berth bay pattern: LB, MB, UB, LB, MB, UB, SL, SU."""
    rem = (seat_num - 1) % 8 + 1
    if rem in (1, 4):
        return "LB"
    elif rem in (2, 5):
        return "MB"
    elif rem in (3, 6):
        return "UB"
    elif rem == 7:
        return "SL"
    else:
        return "SU"

def get_coach_seat_metadata(total_seats: int = 24) -> List[Dict[str, Any]]:
    """Generates complete berth metadata mapping for interactive coach UI."""
    seats = []
    for s in range(1, total_seats + 1):
        btype = get_berth_type(s)
        bay = (s - 1) // 8 + 1
        seats.append({
            "seatNumber": s,
            "berthType": btype,
            "bay": bay,
            "isLowerBerth": btype in ("LB", "SL")
        })
    return seats

# --- 5. Preset Passenger Groups for Backtracking Tests ---
PRESET_GROUPS: Dict[str, List[Dict[str, Any]]] = {
    "family_senior": [
        {"id": "P1", "name": "Ramesh (Grandfather)", "age": 68, "pref": "LB"},
        {"id": "P2", "name": "Kavita (Grandmother)", "age": 65, "pref": "LB"},
        {"id": "P3", "name": "Vikas (Father)", "age": 42, "pref": "ANY"},
        {"id": "P4", "name": "Ananya (Child)", "age": 9, "pref": "ANY"}
    ],
    "business_delegation": [
        {"id": "B1", "name": "Arjun Mehta (Director)", "age": 45, "pref": "LB"},
        {"id": "B2", "name": "Siddharth Rao (VP)", "age": 41, "pref": "UB"},
        {"id": "B3", "name": "Rohit Verma (Architect)", "age": 35, "pref": "MB"}
    ],
    "tourist_couple": [
        {"id": "T1", "name": "Aakash Gupta", "age": 29, "pref": "LB"},
        {"id": "T2", "name": "Pooja Gupta", "age": 27, "pref": "UB"}
    ]
}

# --- 6. Preset Coach Seat Occupancy per Train Fleet Corridor ---
PRESET_OCCUPIED_SEATS: Dict[int, List[int]] = {
    12001: [1, 2, 5, 6, 13, 14],
    12007: [2, 3, 10, 11],
    12259: [1, 2, 3, 4, 5, 6, 7, 8],
    12424: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
    12431: [1, 5, 9, 13, 17, 21],
    12608: [1, 2, 3, 7, 8, 15, 16],
    12626: [3, 4, 11, 12, 19, 20],
    12951: [1, 2, 5, 6, 9, 10, 13, 14]
}

if __name__ == "__main__":
    print("=" * 60)
    print(" Phase 4 Dataset Loaded Successfully!")
    print(f" Stations: {len(STATION_DIRECTORY)} junctions")
    print(f" Network Edges: {len(NETWORK_EDGES)} corridors")
    print(f" Cargo Consignments: {len(CARGO_CONSIGNMENTS)} packages")
    print(f" Preset Groups: {list(PRESET_GROUPS.keys())}")
    print(f" Total Coach Seats: {TOTAL_COACH_SEATS} berths")
    print("=" * 60)
