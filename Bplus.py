from dataclasses import dataclass
from enum import Enum
from typing import Any, Optional


# 1. Define node types
class NodeType(Enum):
    LEAF = 1
    INTERNAL = 2


# 2. Define child pointer
@dataclass
class ChildPointer:
    key: Any
    left: Optional[int]
    right: Optional[int]


# 3. Leaf node
class LeafNode:
    type = NodeType.LEAF

    def __init__(self, keys):
        self.keys = keys


# 4. Internal node
class InternalNode:
    type = NodeType.INTERNAL

    def __init__(self, child_pointers):
        self.child_pointers = child_pointers
        self.keys = [pointer.key for pointer in child_pointers]

    def get_child_pointers_list(self, degree):
        return self.child_pointers[: degree - 1]


# 5. Simulate disk storage
class IndexIOSession:

    def __init__(self, storage):
        self.storage = storage

    def read(self, pointer):
        return self.storage[pointer]


# 6. Find the responsible leaf node
def get_path_to_responsible_node(session, path, node, identifier, degree):

    # Base case: current node is a leaf
    if node.type == NodeType.LEAF:
        path.insert(0, node)
        return

    # Get child pointers
    pointers_list = node.get_child_pointers_list(degree)

    # Examine each pointer
    for i, pointers in enumerate(pointers_list):

        # Identifier is smaller than the current key
        if pointers.key > identifier and pointers.left is not None:

            path.insert(0, node)

            child_node = session.read(pointers.left)

            get_path_to_responsible_node(session, path, child_node, identifier, degree)
            return

        # Last pointer: follow the right branch
        if i == len(pointers_list) - 1 and pointers.right is not None:

            path.insert(0, node)

            child_node = session.read(pointers.right)

            get_path_to_responsible_node(session, path, child_node, identifier, degree)
            return

    raise ValueError(f"No suitable child pointer found for identifier {identifier}")


# 7. Main program
if __name__ == "__main__":

    # Simulated node storage
    session = IndexIOSession(
        {
            1: LeafNode([5, 8]),
            2: LeafNode([10, 15]),
            3: LeafNode([20, 25]),
        }
    )

    # Create root node
    root = InternalNode([ChildPointer(10, 1, 2), ChildPointer(20, 2, 3)])

    degree = 3

    # Take identifier from user
    identifier = int(input("Enter an identifier to search: "))

    # Store the search path
    path = []

    try:
        get_path_to_responsible_node(session, path, root, identifier, degree)

        # Display result
        leaf = path[0]

        print("\nSearch successful!")
        print("Identifier:", identifier)
        print("Responsible leaf:", leaf.keys)

        print("\nComplete search path:")

        for node in path:
            print(node.type.name, "->", node.keys)

    except (ValueError, KeyError) as error:
        print("Search failed:", error)
