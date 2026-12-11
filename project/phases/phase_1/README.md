# Phase 1: Core Data Handling & Ticket Booking

## Overview
Phase 1 implements fundamental linear data structures and recursion principles tailored to railway ticketing systems:
- **Passenger Manifest** using a **Singly Linked List**
- **Undo Operation Tracking** using a **LIFO Stack**
- **Waitlist Management** using a **FIFO Queue**
- **Dynamic Fare Computation** using **Infix-to-Postfix (Shunting-Yard) & Stack Evaluation**
- **Tiered Concession Discount Analysis** comparing **Recursion vs. Iteration**

---

## Data Structures & Complexity Analysis

| Concept | Data Structure | Operation | Time Complexity | Space Complexity | Real-World Railway Context |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Manifest** | Singly Linked List | Insert (End) | $O(n)$ ($O(1)$ with tail) | $O(1)$ | Dynamic passenger onboarding without array reallocation |
| **Manifest** | Singly Linked List | Delete by ID | $O(n)$ search, $O(1)$ link | $O(1)$ | Ticket cancellation without shifting contiguous memory |
| **Undo System** | Stack (LIFO) | Push / Pop | $O(1)$ | $O(1)$ per action | Reversing the most recent booking/cancellation action |
| **Waitlist** | Queue (FIFO) | Enqueue / Dequeue | $O(1)$ | $O(1)$ per ticket | Fair booking dispatch for oversubscribed coaches |
| **Fare Formula** | Stack | Postfix Evaluation | $O(n)$ | $O(n)$ tokens | Disambiguating formulas with precedence brackets |
| **Discount Slabs**| Iteration / Recursion | Slab Calculation | $O(k)$ slabs | $O(1)$ iter / $O(k)$ rec | Calculating tiered passenger concession rates |

---

## File Manifest
- `LinkedList.js` / `LinkedList.ts`: Passenger manifest linked list implementation.
- `Stack.js` / `Stack.ts`: Generic LIFO stack for undo history.
- `Queue.js` / `Queue.ts`: Generic FIFO queue for waitlisted passengers.
- `PostfixCalculator.js` / `PostfixCalculator.ts`: Shunting-Yard parser and evaluation stack for fare calculation.
- `DiscountCalc.js` / `DiscountCalc.ts`: Recursive vs iterative discount slab calculator.
- `phase1_demo.js`: Executable terminal demonstration script.

---

## How to Run

Run the standalone Phase 1 demo directly using Node.js:
```bash
node phases/phase_1/phase1_demo.js
```
