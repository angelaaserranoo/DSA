from binarysearchtree import BinarySearchTree

class BST(BinarySearchTree):
    def countpairs(self, other, k : int):
        if self.size() == 0 or other.size() == 0:
            return 0
        return self._count(self._root, other._root, k, c= 0)

    def _count(self, n1, n2, k, c):
        #No existe el nodo
        if not n1:
            return 0
        obj = k - n1.elem
        if n2.elem == obj:
            return (c + 1 + self._count(n1.right, n2.left, k,  c) + self._count(n1.left, n2.right, k, c))
        else:
            if not n2.right and not n2.left:
                return (self._count(n1.right, n2, k, c) + self._count(n1.left, n2, k, c))
            elif n2.elem > obj:
                return self._count(n1, n2.left, k, c)
            elif n2.elem < obj:
                return self._count(n1, n2.right, k, c)

tree=BST()
for x in [18,11,23,5,15,20, 41]:
	tree.insert(x,x)

tree.draw()


tree2=BST()
for x in [28,21,33,25,30,42]:
	tree2.insert(x,x)

tree2.draw()

tree1 = BST()
tree3 = BST()
print(tree.countpairs(tree2, 46))