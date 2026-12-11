# ============================================================
# PHASE 1 Terminal Demonstration
# ============================================================

import os
import sys
import time

_curr_dir = os.path.dirname(os.path.abspath(__file__))
_parent_dir = os.path.dirname(_curr_dir)
for p in (_curr_dir, _parent_dir):
    if p not in sys.path:
        sys.path.insert(0, p)

try:
    from .LinkedList import LinkedList, Passenger
    from .Stack import Stack, StackAction
    from .Queue import Queue
    from .PostfixCalculator import calculate_fare
    from .DiscountCalc import discount_iterative, discount_recursive
except (ImportError, ValueError):
    from LinkedList import LinkedList, Passenger
    from Stack import Stack, StackAction
    from Queue import Queue
    from PostfixCalculator import calculate_fare
    from DiscountCalc import discount_iterative, discount_recursive

def run_phase1():
    print("=" * 60)
    print(" PHASE 1 DEMO — Core Data Handling")
    print(" Linked List, Stack, Queue, Postfix Calc, Recursion")
    print("=" * 60)

    # 1. Linked List Manifest
    print("\n--- 1. Linked List: Passenger Manifest ---")
    manifest = LinkedList[Passenger]()
    p1 = Passenger("P101", "Ranjana", 24, 1, "confirmed", 5, time.time())
    p2 = Passenger("P102", "Aarav", 30, 2, "confirmed", 3, time.time())
    p3 = Passenger("P103", "Priya", 28, 3, "confirmed", 7, time.time())
    
    manifest.insert(p1)
    manifest.insert(p2)
    manifest.insert(p3)
    print(f"Inserted 3 passengers. Total size: {manifest.size}")

    passengers = manifest.traverse()
    for p in passengers:
        print(f"  [Seat {p.seat_number}] {p.name} (ID: {p.id}, Age: {p.age})")

    # Cancel p2
    removed = manifest.delete(lambda p: p.id == "P102")
    if removed:
        print(f"Cancelled booking for: {removed.name} (ID: {removed.id})")
    print(f"Updated Manifest size: {manifest.size}")

    # 2. Stack Undo Operations
    print("\n--- 2. Stack: Undo Operations ---")
    undo_stack = Stack[StackAction]()
    undo_stack.push(StackAction("book", "Booked Ranjana on Train 12001", time.time(), "P101", "12001", 1))
    undo_stack.push(StackAction("book", "Booked Aarav on Train 12001", time.time(), "P102", "12001", 2))
    print(f"Stack size after 2 bookings: {undo_stack.size}")
    last_action = undo_stack.pop()
    if last_action:
        print(f"Undid action: {last_action.description}")

    # 3. Queue FIFO Waitlist
    print("\n--- 3. Queue: Waitlist FIFO ---")
    waitlist = Queue[Passenger]()
    w1 = Passenger("W201", "Karan", 35, 0, "waitlisted", 5, time.time())
    w2 = Passenger("W202", "Neha", 29, 0, "waitlisted", 5, time.time())
    waitlist.enqueue(w1)
    waitlist.enqueue(w2)
    print(f"Enqueued 2 waitlisted passengers. Queue size: {waitlist.size}")
    promoted = waitlist.dequeue()
    if promoted:
        print(f"Promoted from waitlist: {promoted.name}")

    # 4. Postfix Fare Calculation
    print("\n--- 4. Postfix Fare Calculation ---")
    formula = "base + distance * rate - discount"
    vars_map = {"base": 100.0, "distance": 450.0, "rate": 1.5, "discount": 50.0}
    calc_res = calculate_fare(formula, vars_map)
    print(f"Formula: {formula}")
    print(f"Postfix Tokens: {' '.join(calc_res['postfix'])}")
    print(f"Calculated Total Fare: INR {calc_res['result']:.2f}")

    # 5. Discount Slab Analysis (Iteration vs Recursion)
    print("\n--- 5. Discount Calculation: Iterative vs Recursive ---")
    fare = 750.0
    iter_res = discount_iterative(fare)
    rec_res = discount_recursive(fare)
    print(f"Fare: INR {fare}")
    print(f"Iterative: Discount = INR {iter_res['discount']:.2f}, Function Calls = {iter_res['calls']}")
    print(f"Recursive: Discount = INR {rec_res['discount']:.2f}, Function Calls = {rec_res['calls']}")
    print("=" * 60 + "\n")

if __name__ == "__main__":
    run_phase1()
