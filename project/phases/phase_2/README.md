# Phase 2: Structured & Network Data

## Overview
Phase 2 explores non-linear hierarchical and network data structures reflecting real-world railway administration and geographic track topography:
- **Administrative Hierarchy** modeled via **Binary Tree** with In-order and Level-order (BFS) traversals.
- **Train Indexing & Rapid Retrieval** via **Binary Search Tree (BST)** keyed on unique train numbers.
- **Railway Track Topography** modeled as an **Undirected Weighted Graph** using an Adjacency List.
- **Network Traversal Algorithms**: **Breadth-First Search (BFS)** for fewest transfer hops and **Depth-First Search (DFS)** for route reachability.

---

## Data Structures & Complexity Analysis

| Concept | Data Structure | Operation | Time Complexity | Space Complexity | Real-World Railway Context |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Admin Tree** | Hierarchical Tree | In-order Traversal | $O(n)$ | $O(h)$ stack | Generating alphabetical station/division directories |
| **Admin Tree** | Hierarchical Tree | Level-order (BFS) | $O(n)$ | $O(w)$ queue | Administrative reporting tier-by-tier |
| **Train Index** | Binary Search Tree | Search by Train No. | $O(\log n)$ avg / $O(n)$ worst | $O(h)$ stack | Fast lookup among thousands of scheduled trains |
| **Track Topology** | Graph (Adj List) | Storage | $O(V + E)$ | $O(V + E)$ | Memory-efficient network map of stations and tracks |
| **Route Hops** | Graph | BFS Traversal | $O(V + E)$ | $O(V)$ queue | Finding journeys with the fewest connecting stations |
| **Reachability** | Graph | DFS Traversal | $O(V + E)$ | $O(V)$ stack | Verifying if a disrupted track maintains train connectivity |

---

## File Manifest
- `BinaryTree.js` / `BinaryTree.ts`: Hierarchical binary tree with In-order and Level-order traversals.
- `BinarySearchTree.js` / `BinarySearchTree.ts`: Binary Search Tree keyed on train numbers with comparison step tracking.
- `Graph.js` / `Graph.ts`: Adjacency list graph with BFS and DFS implementations.
- `phase2_demo.js`: Standalone terminal demonstration script.

---

## How to Run

```bash
node phases/phase_2/phase2_demo.js
```
