class Node:
    """A node in a Binary Search Tree."""

    def __init__(self, key=0):
        self.key = key
        self.left = None
        self.right = None


def bst_sort(arr):
    """
    Sort an array using Binary Search Tree.

    Args:
        arr: List of elements to sort

    Returns:
        List: Sorted array
    """
    if not arr:
        return []

    # Build BST
    root = None
    for item in arr:
        root = _insert_recursive(root, item)

    # Extract sorted elements via in-order traversal
    sorted_arr = []
    _inorder_traversal(root, sorted_arr)

    return sorted_arr


def _insert_recursive(root, key):
    """
    Recursively insert a key into BST.

    Args:
        root: Current root node
        key: Value to insert

    Returns:
        Node: Updated root node
    """
    # If tree is empty, create new node
    if root is None:
        return Node(key)

    # Recur down the tree
    if key < root.key:
        root.left = _insert_recursive(root.left, key)
    elif key > root.key:
        root.right = _insert_recursive(root.right, key)
    # If key already exists, we can either ignore it or handle duplicates

    return root


def _inorder_traversal(root, result):
    """
    Perform in-order traversal to get sorted elements.

    Args:
        root: Current root node
        result: List to store sorted elements
    """
    if root is not None:
        _inorder_traversal(root.left, result)
        result.append(root.key)
        _inorder_traversal(root.right, result)


# Example usage
if __name__ == "__main__":
    arr = [5, 4, 7, 2, 11]
    sorted_arr = bst_sort(arr)
    print("Original:", arr)
    print("Sorted:", sorted_arr)
