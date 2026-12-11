# ============================================================
# PHASE 2 Terminal Demonstration — Graphical & Structured Output
# ============================================================

import sys
if hasattr(sys.stdout, 'reconfigure'):
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

try:
    from .BinaryTree import BinaryTree, TreeData, TreeNode
    from .BinarySearchTree import BinarySearchTree, TrainRecord, BSTNode
    from .Graph import Graph
except ImportError:
    from BinaryTree import BinaryTree, TreeData, TreeNode
    from BinarySearchTree import BinarySearchTree, TrainRecord, BSTNode
    from Graph import Graph

def print_binary_tree_graph(node: TreeNode, prefix: str = "", is_root: bool = True):
    if node is None:
        return
    badge = f"[{node.data.type.upper()}]"
    if is_root:
        print(f"  {badge} {node.data.name} (ID: {node.data.id})")
        prefix = "  "
    else:
        print(f"{prefix}{node.data.name} ({badge})")

    children = []
    if node.left: children.append((node.left, "L"))
    if node.right: children.append((node.right, "R"))

    for idx, (child, label) in enumerate(children):
        is_last = (idx == len(children) - 1)
        connector = "+-- " if is_last else "|-- "
        child_prefix = prefix + ("    " if is_last else "|   ")
        print(f"{prefix}{connector}[{label}] ", end="")
        print_binary_tree_graph(child, child_prefix, False)

def print_bst_graph(node: BSTNode, prefix: str = "", is_root: bool = True):
    if node is None:
        return
    if is_root:
        print(f"  [ROOT] Train #{node.data.number} - {node.data.name}")
        prefix = "  "
    else:
        print(f"Train #{node.data.number} ({node.data.name})")

    children = []
    if node.left: children.append((node.left, "Left <"))
    if node.right: children.append((node.right, "Right >"))

    for idx, (child, label) in enumerate(children):
        is_last = (idx == len(children) - 1)
        connector = "+-- " if is_last else "|-- "
        child_prefix = prefix + ("    " if is_last else "|   ")
        print(f"{prefix}{connector}[{label}] ", end="")
        print_bst_graph(child, child_prefix, False)

def print_graph_network_map(g: Graph):
    print("  +-------------------------------------------------------------+")
    for st in g.get_stations():
        neighbors = g.get_neighbors(st)
        conn_str = " | ".join([f"{e.to} ({int(e.distance)}km, Rs.{int(e.fare)})" for e in neighbors])
        print(f"  | [{st:^6}] ---> {conn_str}")
    print("  +-------------------------------------------------------------+")

def run_phase2():
    print("=" * 70)
    print("   PHASE 2 DEMO -- Structured & Network Data (Graphical Output)")
    print("   Binary Tree, Binary Search Tree (BST), Railway Graph (BFS/DFS)")
    print("=" * 70)

    # 1. Binary Tree Hierarchy
    print("\n--- 1. Binary Tree: Administrative Station Hierarchy ---")
    st = BinaryTree()
    nodes = [
        TreeData("N1", "Northern Zone", "zone"),
        TreeData("N2", "Delhi Division", "division"),
        TreeData("N3", "Ambala Division", "division"),
        TreeData("N4", "New Delhi Station", "station"),
        TreeData("N5", "Chandigarh Station", "station")
    ]
    for n in nodes:
        st.root = st.insert(st.root, n)

    print("\n  [GRAPHICAL BINARY TREE REPRESENTATION]")
    print_binary_tree_graph(st.root)

    print(f"\nTotal Nodes: {st.count(st.root)}")
    in_order_nodes = st.in_order(st.root)
    print("In-Order Traversal (Alphabetical / Sorted):")
    print("  " + " -> ".join([f"[{n.type.upper()}] {n.name}" for n in in_order_nodes]))

    level_order_nodes = st.level_order()
    print("Level-Order Traversal (BFS Hierarchy):")
    print("  " + " -> ".join([f"[{n.type.upper()}] {n.name}" for n in level_order_nodes]))

    # 2. Binary Search Tree (BST)
    print("\n--- 2. Binary Search Tree: O(log n) Train Number Indexing ---")
    bst = BinarySearchTree()
    trains = [
        TrainRecord(12001, "Shatabdi Express", "NDLS", "BPL", "06:00", "14:30", 1250.0, 5, 5, 700.0),
        TrainRecord(12259, "Duronto Express", "NDLS", "SDAH", "20:00", "12:40", 2100.0, 4, 4, 1450.0),
        TrainRecord(12431, "Rajdhani Express", "TVC", "NZM", "19:15", "12:35", 3400.0, 6, 6, 2848.0),
        TrainRecord(12626, "Kerala Express", "NDLS", "TVC", "20:10", "19:00", 1850.0, 5, 5, 3030.0)
    ]
    for t in trains:
        bst.insert(t)

    print("\n  [GRAPHICAL BST TRAIN INDEX STRUCTURE]")
    print_bst_graph(bst.root)

    print(f"\nBST Total Indexed Trains: {bst.size}")
    search_res = bst.search_with_steps(12431)
    if search_res["record"]:
        path_str = " -> ".join([str(num) for num in search_res.get("path", [])])
        print(f"BST Lookup (12431): Found '{search_res['record'].name}' in {search_res['steps']} steps.")
        print(f"  Search Traversal Path: {path_str}")

    # 3. Graph Railway Network (BFS & DFS)
    print("\n--- 3. Graph: Railway Network Topology & Reachability ---")
    g = Graph()
    edges = [
        ("NDLS", "CNB", 440, 550),
        ("CNB", "PRYJ", 195, 280),
        ("PRYJ", "DDU", 150, 220),
        ("DDU", "PNBE", 210, 310),
        ("NDLS", "AGC", 195, 250),
        ("AGC", "GWL", 118, 160)
    ]
    for src, dst, dist, fare in edges:
        g.add_edge(src, dst, dist, fare)

    print("\n  [GRAPHICAL NETWORK TOPOLOGY ADJACENCY MAP]")
    print_graph_network_map(g)

    bfs_res = g.bfs("NDLS", "PNBE")
    print(f"\nBFS Reachability (NDLS -> PNBE): Reachable = {bfs_res['reachable']}, Shortest Hops = {bfs_res['hops']}")
    print(f"  BFS Shortest Path: {' ---> '.join(bfs_res['path'])}")

    dfs_res = g.dfs("NDLS", "PNBE")
    print(f"DFS Visited Order: {' ---> '.join(dfs_res['visitedOrder'])}")
    print("=" * 70 + "\n")

if __name__ == "__main__":
    run_phase2()
