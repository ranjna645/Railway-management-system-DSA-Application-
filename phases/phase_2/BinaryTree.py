# ============================================================
# PHASE 2 — Binary Tree: Zone → Division → Station hierarchy
# ============================================================
# WHY a Binary Tree: Station data is naturally hierarchical in
# real railway data (Zone → Division → Station). The tree
# mirrors this directly instead of faking hierarchy with a
# flat list.
# ============================================================

from typing import Optional, List, Dict, Any

class TreeData:
    def __init__(self, node_id: str, name: str, node_type: str):
        self.id = node_id
        self.name = name
        self.type = node_type  # 'zone' | 'division' | 'station'

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "type": self.type
        }

class TreeNode:
    def __init__(self, data: TreeData):
        self.data = data
        self.left: Optional['TreeNode'] = None
        self.right: Optional['TreeNode'] = None

class BinaryTree:
    def __init__(self):
        self.root: Optional[TreeNode] = None

    def insert(self, root: Optional[TreeNode], data: TreeData) -> TreeNode:
        if root is None:
            return TreeNode(data)

        if data.name < root.data.name:
            root.left = self.insert(root.left, data)
        else:
            root.right = self.insert(root.right, data)
        return root

    def in_order(self, node: Optional[TreeNode] = None, result: Optional[List[TreeData]] = None, is_root_call: bool = True) -> List[TreeData]:
        if result is None:
            result = []
        if node is None and is_root_call:
            node = self.root

        if node is not None:
            if node.left:
                self.in_order(node.left, result, False)
            result.append(node.data)
            if node.right:
                self.in_order(node.right, result, False)
        return result

    def level_order(self) -> List[TreeData]:
        result: List[TreeData] = []
        if self.root is None:
            return result

        queue: List[TreeNode] = [self.root]
        while queue:
            node = queue.pop(0)
            result.append(node.data)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        return result

    def count(self, node: Optional[TreeNode] = None, is_root_call: bool = True) -> int:
        if node is None and is_root_call:
            node = self.root
        if node is None:
            return 0
        return 1 + self.count(node.left, False) + self.count(node.right, False)

    def to_tree_dict(self, node: Optional[TreeNode] = None, is_root_call: bool = True) -> Optional[Dict[str, Any]]:
        if node is None and is_root_call:
            node = self.root
        if node is None:
            return None
        return {
            "id": node.data.id,
            "name": node.data.name,
            "type": node.data.type,
            "left": self.to_tree_dict(node.left, False),
            "right": self.to_tree_dict(node.right, False)
        }

