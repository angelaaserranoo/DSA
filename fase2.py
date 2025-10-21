from bst import BinarySearchTree
from bst import BinaryNode

class AVLTree(BinarySearchTree):

    # Override insert method from base class to keep it as AVL
    def insert(self, elem: object) -> None:
        """inserts a new node, with key and element elem"""
        self._root=self._insert(self._root,elem)

    def _insert(self, node: BinaryNode, elem: object) -> BinaryNode:
        """gets a node, searches the place to insert a new node with element e (using super()._insert),  and then,
        the function has to balance the node returned by the function super.()_insert"""
        node = super()._insert(node, elem)
        node = self._rebalance(node)
        return node

    # Override remove method from base class to keep it as AVL
    def remove(self, elem: object) -> None:
        self._root = self._remove(self._root, elem)

    def _remove(self, node: BinaryNode, elem: object) -> BinaryNode:
        """ gets a node, searches the node with element elem in the subtree that hangs down node , and
        then remove this node (using super()._remove). After this, the function has to balance the node returned by the function super()._remove"""
        node = super()._remove(node, elem)
        node = self._rebalance(node)
        return node

    def _rebalance(self, node: BinaryNode) -> BinaryNode:
        """rebalance the node, and return the new node"""
        if node is None:
            return node
        if self._height(node.left) - self._height(node.right) > 1:
            if self._height(node.left.left) >= self._height(node.left.right):
                node = self._rotate_right(node)
            else:
                node = self._rotate_left_right(node)
        elif self._height(node.right) - self._height(node.left) > 1:
            if self._height(node.right.right) >= self._height(node.right.left):
                node = self._rotate_left(node)
            else:
                node = self._rotate_right_left(node)
        return node


    def _rotate_left(self, node: BinaryNode) -> BinaryNode:
        """rotate the node to the left"""
        new_root = node.right
        node.right = new_root.left
        new_root.left = node
        return new_root

    def _rotate_right(self, node: BinaryNode) -> BinaryNode:
        """rotate the node to the right"""
        new_root = node.left
        node.left = new_root.right
        new_root.right = node
        return new_root

    def _rotate_left_right(self, node: BinaryNode) -> BinaryNode:
        """rotate the node to the left-right"""
        node.left = self._rotate_left(node.left)
        return self._rotate_right(node)

    def _rotate_right_left(self, node: BinaryNode) -> BinaryNode:
        """rotate the node to the right-left"""
        node.right = self._rotate_right(node.right)
        return self._rotate_left(node)


