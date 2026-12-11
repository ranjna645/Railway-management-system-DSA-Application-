from typing import Dict, List, Set, Any

class GroupMember:
    def __init__(self, member_id: str, name: str):
        self.id = member_id
        self.name = name

class SeatAllocation:
    def __init__(self, seat_number: int, passenger_id: str, passenger_name: str):
        self.seat_number = seat_number
        self.passenger_id = passenger_id
        self.passenger_name = passenger_name

    def to_dict(self) -> Dict[str, Any]:
        return {
            "seatNumber": self.seat_number,
            "passengerId": self.passenger_id,
            "passengerName": self.passenger_name
        }

def allocate_group_seats(group: List[GroupMember], occupied: Set[int], total_seats: int) -> Dict[str, Any]:
    steps: List[Dict[str, Any]] = []
    allocations: List[SeatAllocation] = []
    n = len(group)

    def try_seat(index: int, start_seat: int) -> bool:
        for s in range(start_seat, total_seats - (n - index) + 2):
            if s in occupied:
                continue
            if index > 0 and s != allocations[index - 1].seat_number + 1:
                continue

            # Place
            allocations.append(SeatAllocation(s, group[index].id, group[index].name))
            occupied.add(s)

            steps.append({
                "description": f"Try {group[index].name} → seat {s}",
                "allocations": [a.to_dict() for a in allocations],
                "backtracked": False
            })

            if index == n - 1:
                return True

            if try_seat(index + 1, s + 1):
                return True

            # Backtrack
            steps.append({
                "description": f"Backtrack: seat {s} doesn't work for {group[index].name}, trying next",
                "allocations": [a.to_dict() for a in allocations],
                "backtracked": True
            })
            allocations.pop()
            occupied.remove(s)

        return False

    success = try_seat(0, 1)
    return {
        "success": success,
        "allocations": allocations,
        "steps": steps
    }
