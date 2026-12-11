# ============================================================
# PHASE 4 — Backtracking Algorithm: Constraint-Satisfaction Coach Berth Allocation
# ============================================================
# Theoretical Foundation:
# Backtracking is an algorithmic paradigm that searches a state space
# tree depth-first. At each node, it evaluates feasibility constraints.
# If a constraint is violated, the sub-tree is immediately PRUNED,
# state changes are rolled back, and the algorithm BACKTRACKS to
# test alternative branches.
#
# Real-World Railway Domain Application:
# In Indian Railways ticketing (IRCTC), group and family reservations
# require placing passengers in contiguous/adjacent coach berths while
# simultaneously satisfying:
#   1. Contiguity / Proximity: Family members seated in adjacent berths / same bay.
#   2. Senior Citizen Rule: Travelers aged >= 60 must be assigned Lower Berth (LB).
#   3. Collision Avoidance: Cannot overwrite already reserved / occupied berths.
#   4. State Rollback: Reverting allocations immediately upon hitting a dead-end.
# ============================================================

from typing import Dict, List, Set, Any, Optional, Tuple

def get_berth_type(seat_num: int) -> str:
    """Returns standard Indian Railways berth type (LB, MB, UB, SL, SU)."""
    rem = (seat_num - 1) % 8 + 1
    if rem in (1, 4):
        return "LB"  # Lower Berth
    elif rem in (2, 5):
        return "MB"  # Middle Berth
    elif rem in (3, 6):
        return "UB"  # Upper Berth
    elif rem == 7:
        return "SL"  # Side Lower
    else:
        return "SU"  # Side Upper

class GroupMember:
    def __init__(self, member_id: str, name: str, age: int = 30, pref: str = "ANY"):
        self.id = str(member_id)
        self.name = str(name)
        self.age = int(age)
        self.pref = str(pref).upper()  # 'LB', 'MB', 'UB', 'ANY'

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "age": self.age,
            "pref": self.pref,
            "isSenior": self.age >= 60
        }

class SeatAllocation:
    def __init__(self, seat_number: int, member: GroupMember, berth_type: str, bay: int, satisfies_pref: bool):
        self.seat_number = seat_number
        self.member = member
        self.berth_type = berth_type
        self.bay = bay
        self.satisfies_pref = satisfies_pref

    def to_dict(self) -> Dict[str, Any]:
        return {
            "seatNumber": self.seat_number,
            "passengerId": self.member.id,
            "passengerName": self.member.name,
            "age": self.member.age,
            "isSenior": self.member.age >= 60,
            "berthType": self.berth_type,
            "bay": self.bay,
            "satisfiesPreference": self.satisfies_pref
        }

def allocate_group_seats(
    group: List[GroupMember],
    occupied_seats: Set[int],
    total_seats: int = 24,
    require_contiguous: bool = True
) -> Dict[str, Any]:
    """
    Backtracking Constraint-Satisfaction algorithm to allocate group coach berths.
    
    Constraints:
      1. Availability: Seat not in occupied_seats.
      2. Contiguity: If require_contiguous is True, seats must be adjacent or within the same bay.
      3. Senior Citizens: Age >= 60 given strong preference for Lower Berth (LB).
    """
    occupied = set(occupied_seats)
    allocations: List[SeatAllocation] = []
    steps: List[Dict[str, Any]] = []
    backtrack_count = [0]
    n = len(group)

    if n == 0:
        return {
            "success": True,
            "allocations": [],
            "steps": ["Group is empty."],
            "detailedSteps": [],
            "backtrackCount": 0,
            "coachLayout": []
        }

    # Sort group so senior citizens (age >= 60) are processed first to guarantee Lower Berths
    sorted_group = sorted(group, key=lambda m: (0 if m.age >= 60 else 1, m.id))

    def is_valid_placement(index: int, seat: int) -> Tuple[bool, str]:
        # Constraint 1: Seat bounds & occupied check
        if seat < 1 or seat > total_seats:
            return False, f"Seat {seat} out of coach range [1..{total_seats}]"
        if seat in occupied:
            return False, f"Seat {seat} is already OCCUPIED / RESERVED"

        # Constraint 2: Contiguity / Bay constraint
        if index > 0 and require_contiguous:
            prev_seat = allocations[index - 1].seat_number
            # Contiguous if adjacent seat (prev + 1) or in same 8-berth bay
            prev_bay = (prev_seat - 1) // 8 + 1
            curr_bay = (seat - 1) // 8 + 1
            if seat != prev_seat + 1 and curr_bay != prev_bay:
                return False, f"Seat {seat} breaks contiguity with previous seat {prev_seat} (different coach bay)"

        # Constraint 3: Senior Citizen preference
        member = sorted_group[index]
        btype = get_berth_type(seat)
        if member.age >= 60:
            # If Lower Berth is available in coach, don't put senior on Upper Berth
            if btype in ("UB", "SU"):
                available_lbs = [s for s in range(1, total_seats + 1) if s not in occupied and get_berth_type(s) in ("LB", "SL")]
                if available_lbs:
                    return False, f"Senior citizen {member.name} (age {member.age}) assigned Upper berth {seat} ({btype}) while Lower berths exist"

        return True, "Valid"

    def backtrack(index: int, start_seat: int) -> bool:
        if index == n:
            return True

        member = sorted_group[index]

        # Scan candidate seats
        for s in range(start_seat, total_seats + 1):
            valid, reason = is_valid_placement(index, s)

            steps.append({
                "stepNumber": len(steps) + 1,
                "type": "TRY",
                "passenger": member.name,
                "seat": s,
                "berthType": get_berth_type(s),
                "backtracked": False,
                "description": f"Trying {member.name} (Age {member.age}) -> Seat {s} ({get_berth_type(s)})... {'[OK]' if valid else '[REJECTED: ' + reason + ']'}"
            })

            if not valid:
                continue

            # Forward placement (Commit)
            btype = get_berth_type(s)
            bay_id = (s - 1) // 8 + 1
            satisfies_pref = (member.pref == "ANY") or (member.pref == btype) or (member.age >= 60 and btype in ("LB", "SL"))
            allocation = SeatAllocation(s, member, btype, bay_id, satisfies_pref)

            allocations.append(allocation)
            occupied.add(s)

            steps.append({
                "stepNumber": len(steps) + 1,
                "type": "ASSIGN",
                "passenger": member.name,
                "seat": s,
                "berthType": btype,
                "backtracked": False,
                "description": f"Assigned {member.name} -> Seat {s} ({btype}, Bay {bay_id}). Recursing to next passenger..."
            })

            # Next seat candidate for contiguous search
            next_start = s + 1 if require_contiguous else 1
            if backtrack(index + 1, next_start):
                return True

            # DEAD END REACHED -> Rollback & Backtrack
            backtrack_count[0] += 1
            steps.append({
                "stepNumber": len(steps) + 1,
                "type": "BACKTRACK",
                "passenger": member.name,
                "seat": s,
                "backtracked": True,
                "description": f"BACKTRACK: Reverting seat {s} for {member.name} due to subsequent allocation conflict."
            })
            allocations.pop()
            occupied.remove(s)

        return False

    success = backtrack(0, 1)

    # Build complete coach layout matrix for visual rendering in terminal & web UI
    allocated_seat_map = {a.seat_number: a for a in allocations}
    coach_layout = []
    for s in range(1, total_seats + 1):
        btype = get_berth_type(s)
        bay_id = (s - 1) // 8 + 1
        if s in allocated_seat_map:
            alloc = allocated_seat_map[s]
            status = "ALLOCATED"
            p_name = alloc.member.name
            p_age = alloc.member.age
        elif s in occupied_seats:
            status = "OCCUPIED"
            p_name = "Reserved Passenger"
            p_age = None
        else:
            status = "FREE"
            p_name = None
            p_age = None

        coach_layout.append({
            "seatNumber": s,
            "bay": bay_id,
            "berthType": btype,
            "status": status,
            "passengerName": p_name,
            "age": p_age
        })

    return {
        "success": success,
        "allocations": [a.to_dict() for a in allocations],
        "totalSeats": total_seats,
        "occupiedSeats": sorted(list(occupied_seats)),
        "backtrackCount": backtrack_count[0],
        "coachLayout": coach_layout,
        "steps": [s["description"] for s in steps],
        "detailedSteps": steps
    }
