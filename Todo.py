# -*- coding: utf-8 -*-
"""
Created on Thu May 19 15:40:32 2022

@author: ferna
"""

"""Listas simples"""
class SNode:
  def __init__(self, e, next=None):
    self.elem = e
    self.next = next

class SList:

  def __init__(self):
    self.head=None
    self.size=0
    
  def addFirst(self,e):
    newNode=SNode(e)
    newNode.next=self.head
    self.head=newNode 
    self.size=self.size+1
    
  def addLast(self,e):
    if self.isEmpty():
      self.addFirst(e)
    else:
      newNode=SNode(e)
      current=self.head
      while current.next is not None:
        current=current.next
        current.next=newNode
      self.size=self.size+1
      
  def isEmpty(self):
    return self.head is None

  def __len__(self):
    return self.size

  def removeFirst(self):
    result=None
    if self.head is None:
      print('Error: list is empty!')
    else:  
      result=self.head.elem
      self.head=self.head.next
      self.size=self.size-1
    
    return result
    
  def removeLast(self):
    result=None
    if self.head is None:
      print('Error: list is empty!')
    else:
      previous=None
      current=self.head
      while current.next is not None:
          previous=current
          current=current.next

      if previous is None:
        result=self.removeFirst()
      else: 
        result=current.elem
        previous.next=None
        self.size=self.size-1
    
    return result

  
  def __str__(self):
    temp=self.head
    result=''
    while temp is not None:
      result=result+','+str(temp.elem)
      temp=temp.next
    if len(result)>0:
      result=result[1:]
    return result
    
    
  def getAt(self,index):
    if index<0 or index>=self.size:
      print(index,'error: index out of range')
      return None
    i=0
    current=self.head
    while  i<index:
      current=current.next
      i+=1
    return current.elem
      
      
  def index(self,e):    
    index=-1
    
    found=False
    
    current=self.head
    while current is not None and found==False:
      if current.elem==e:
        found=True   
      current=current.next
      index=index+1

    if found:
      return index
    else:
      return -1
    
    
  def insertAt(self,index,e):
 
    if index<0 or index>self.size:
      print(index, 'Error: index out of range')
      return 
   
  
    if index==0:
      self.addFirst(e)

    else:
      i=0
      previous=self.head
      while i<index-1:
        previous=previous.next
        i=i+1
      newNode=SNode(e)
      newNode.next = previous.next
      previous.next = newNode
      self.size += 1

      
  def removeAt(self,index):
    if index<0 or index>=self.size:
      print(index,'Error: index out of range')
      return None
       
    if index==0:
      return self.removeFirst()
    elif index==self.size-1:
      return self.removeLast()
    else:
      i=0
      previous=self.head
      while i<index-1:
        previous=previous.next
        i=i+1      
      result=previous.next.elem
      previous.next = previous.next.next
      self.size=self.size-1
      return result
  
"""Listas dobles"""
class DNode:
  def __init__(self,elem,next=None,prev=None ):
    self.elem = elem
    self.next = next
    self.prev = prev
    
    
class DList:
    def __init__(self):
        """creates an empty list"""
        self._head=None
        self._tail=None
        self._size=0
    
    def __len__(self):
        return self._size

    def isEmpty(self):
        """Checks if the list is empty"""
        #return self.head == None   
        return len(self)==0

    
    def __str__(self):
        """Returns a string with the elements of the list"""
        ###This functions returns the same format used 
        ###by the Python lists, i.e, [], ['i'], ['a', 'b', 'c', 'd']
        ###[1], [3, 4, 5]
        nodeIt=self._head
        result='['
        while nodeIt:
            if type(nodeIt.elem)==int:
                result+= str(nodeIt.elem)+ ", "
            else:
                result+= "'"+str(nodeIt.elem)+ "', "
            nodeIt=nodeIt.next
        
        if len(result)>1:
            result=result[:-2]

        result+=']'
        return result

    
    def addFirst(self,e):
        """Add a new element, e, at the beginning of the list"""
        #create the new node
        newNode=DNode(e)                                   
        #the new node must point to the current head
        
        if self.isEmpty():                                
            self._tail=newNode                               
        else:
            newNode.next=self._head                          
            self._head.prev=newNode                          
        
        #update the reference of head to point the new node
        self._head=newNode                                 
        #increase the size of the list  
        self._size+=1                             
        
    

    def addLast(self,e):
        """Add a new element, e, at the end of the list"""
        #create the new node
        newNode=DNode(e)
        
        if self.isEmpty():
            self._head=newNode
        else:
            newNode.prev=self._tail
            self._tail.next=newNode
        
        #update the reference of head to point the new node
        self._tail=newNode
        #increase the size of the list  
        self._size+=1

   
   
    def removeFirst(self):
        """Returns and remove the first element of the list"""
        result=None
        if self.isEmpty():
            print("Error: list is empty")
        else:
            result=self._head.elem 
            
            self._head= self._head.next 
            if self._head==None:
                self._tail=None
            else:
                self._head.prev = None

            self._size-=1

        return result
    
    def removeLast(self):
        """Returns and remove the last element of the list"""
        result=None

        if self.isEmpty():
            print("Error: list is empty")
        else:
            result=self._tail.elem                       
            self._tail= self._tail.prev                 
            if self._tail==None:
                self._head=None
            else:
                self._tail.next = None

            self._size-=1

        return result
  
 
    def getAt(self,index):
        """return the element at the position index.
        If the index is an invalid position, the function
        will return -1"""
        result=None
        if index not in range(0,len(self)): 
            print(index,'Error getAt: index out of range')
        else:
            nodeIt=self._head
            i=0
            while nodeIt and i<index:
                nodeIt=nodeIt.next
                i+=1

            #nodeIt is at the position index
            result=nodeIt.elem

        return result

    def index(self,e):
        """returns the first position of e into the list.
        If e does not exist in the list, 
        then the function will return -1"""
        nodeIt=self._head
        index=0
        while nodeIt:
            if nodeIt.elem==e:
                return index
            nodeIt=nodeIt.next
            index+=1
            
        #print(e,' does not exist!!!')
        return -1 

    def insertAt(self,index,e):
        if index not in range(len(self)+1):
            print('Error: index out of range')
        elif index==0:
            self.addFirst(e)
        elif index==len(self): 
            self.addLast(e)
        else:
            nodeIt=self._head
            for i in range(index):
                nodeIt=nodeIt.next
            #nodeIt is the node at the index
            previous=nodeIt.prev
        
            newNode=DNode(e)
            #we have to insert the new node before nodeIt
            newNode.next=nodeIt
            newNode.prev=previous

            previous.next=newNode
            nodeIt.prev=newNode
            self._size+=1
            
    def removeAt(self,index):
        """This methods removes the node at the index position in the list"""
        
        #We must check that index is a right position in the list
        #Remember that the indexes in a list can range from 0 to size-1
        result=None
        if index not in range(len(self)): 
            print(index,'Error removeAt: index out of range')
        elif index==0:
            result= self.removeFirst()
        elif index==len(self)-1:
            result= self.removeLast()
        else:
            nodeIt=self._head
            for i in range(index):
                nodeIt=nodeIt.next

            #nodeIt is the node to be removed
            result=nodeIt.elem
            prevNode=nodeIt.prev
            nextNode=nodeIt.next
            
            prevNode.next=nextNode
            nextNode.prev=prevNode
            self._size-=1
        
        return result
"""Remove smaller lista simple"""

class SList2(SList):
   
    def removeSmaller2(self, x):
        
        prev = None
        node = self.head

        while node!=None:     
            if node.elem < x:
               #borrar el nodo node 
                if node == self.head: #prev==None
                    self.head = self.head.next
                else:
                    prev.next = node.next
                    node=prev
                self.size -= 1

                

            prev = node
            node = node.next   
  
"""Move last to front k lista simples"""
def moveLastToFront(self,k):
        """Move the last k elements to the front of the list"""

        """- Big-O=O(n).                              
        - Best Case: k<=0 or k>=len(l) => O(1), no recorre la lista
        - Worst Case: Cada nodo se visita una única vez, por tanto, la complejidad es O(n). 
        El peor caso es que la lista no esté vacía y k sea válido, para cualquier valor, siempre 
        es necesario recorrer toda la lista, y visita cada nodo una vez"""


        if k<=0 or k>=self.size:
            print(k,' should be greater than 0 and smaller than ', self.size)
            return
        
        newLast=self.head
        i=0
        while i<len(self)-k-1:
            newLast=newLast.next
            i+=1

        
        newHead=newLast.next
        newLast.next=None


        lastNode=newHead
        while lastNode.next:
            lastNode=lastNode.next
            
        lastNode.next=self.head
        self.head=newHead
            
"""Skip remove m y n"""

def skipMremoveN(self,M,N):
        if M<=0 or N<=0:
            print('M and N should be greater than 0')
            return
        
        current=self.head
        while current:
            previous = None
            m = 0
            n = 0
            while m<M and current:
                previous = current
                current = current.next
                m+=1
            while n<N and current:
                previous.next = current.next
                current = current.next
                self.size -= 1
                n+=1
"""Remove Pattern borrando todos"""
def removePattern(self):
     if self.isEmpty():
         print('The list is empty')
         return 0
     
     count=0
     prev=self.head
     x=prev.element
     nodeIt=prev.next

     while nodeIt:
         if nodeIt.element==2*x:
             x=nodeIt.element
             prev.next=nodeIt.next
             self.size-=1
             count+=1
         else:
             x=nodeIt.element
             prev=nodeIt
             
         nodeIt=nodeIt.next
             
     return count
"""Remove Pattern sin borrar el primer elemento de cada secuencia""" 
def removePattern(self):
    if self.size == 0 or self.size == 1:
        return 0
    current = self.head
    elemento = current.elem
    borrados =0 
    while current.next:
        if current.next.elem == elemento *2:
            borrados += 1
            elemento = current.next.elem
            current.next = current.next.next
        else:
            current = current.next
            elemento = current.elem
    return borrados

"""isSorted is sorted issorted comprobar si la lista esta odenada"""
def isSorted(self):
    if self.isEmpty():
        return True
    prev=self.head
    node=prev.next
    while node:
        if prev.element>node.element:
            return False
    prev=node
    node=node.next
    return True

"""------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------"""
"""Arboles"""
"""BinaryTree"""
class BinaryNode:

    def __init__(self, elem: object, node_left: 'BinaryNode' = None, node_right: 'BinaryNode' = None) -> None:
        self.elem = elem
        self.left = node_left
        self.right = node_right

    def __eq__(self, other: 'BinaryNode') -> bool:
        """checks if two nodes (subtrees) are equal o not"""
        return other is not None and self.elem == other.elem and self.left == other.left and self.right == other.right

    def __str__(self):
        return str(self.elem)


class BinaryTree:
    def __init__(self) -> None:
        """creates an empty binary tree
        I only has an attribute: _root"""
        self._root = None

    def __eq__(self, other: 'BinaryTree') -> bool:
        """checks if two binary trees are equal o not"""
        return other is not None and self._root == other._root

    def size(self) -> int:
        """Returns the number of nodes"""
        return self._size(self._root)

    def _size(self, node: BinaryNode) -> int:
        """return the size of the subtree from node"""
        if node is None:
            return 0
        else:
            return 1 + self._size(node.left) + self._size(node.right)

    def height(self) -> int:
        """Returns the height of the tree"""
        return self._height(self._root)

    def _height(self, node: BinaryNode) -> int:
        """return the height of node"""
        if node is None:
            return -1
        else:
            return 1 + max(self._height(node.left), self._height(node.right))

    def preorder(self) -> None:
        """prints the preorder (root, left, right) traversal of the tree"""
        # self.draw()
        print('Preorder traversal: ', end=' ')  # end=' ' avoid the newline
        self._preorder(self._root)
        print()

    def _preorder(self, node: BinaryNode) -> None:
        """prints the preorder (root, left, right) traversal of the subtree
        than hangs from node"""
        if node is not None:
            print(node.elem, end=' ')  # end=' ' avoid new line
            self._preorder(node.left)
            self._preorder(node.right)

    def preorder_list(self) -> list:
        """returns a list with the preorder traversal"""
        # self.draw()
        result = []
        self._preorder_list(self._root, result)
        return result

    def _preorder_list(self, node: BinaryNode, pre_list: list) -> None:
        """populates pre_list with the preorder traversal of the subtree node"""
        if node is not None:
            pre_list.append(node.elem)
            self._preorder_list(node.left, pre_list)
            self._preorder_list(node.right, pre_list)

    def postorder(self) -> None:
        """prints the postorder (left, right, root)  traversal of the tree"""
        # self.draw()
        print('Postorder traversal: ', end=' ')  # end=' ' avoid the newline
        self._postorder(self._root)
        print()

    def _postorder(self, node: BinaryNode) -> None:
        """prints the postorder (left, right, root) traversal of the subtree
        than hangs from node"""
        if node is not None:
            self._postorder(node.left)
            self._postorder(node.right)
            print(node.elem, end=' ')  # end=' ' avoid new line

    def postorder_list(self) -> list:
        """returns a list with the postorder traversal of the tree"""
        # self.draw()
        result = []
        self._postorder_list(self._root, result)
        return result

    def _postorder_list(self, node: BinaryNode, post_list: list) -> None:
        """populates post_list with the postorder traversal of the subtree node"""
        if node is not None:
            self._postorder_list(node.left, post_list)
            self._postorder_list(node.right, post_list)
            post_list.append(node.elem)

    def inorder(self) -> None:
        """prints the inorder (left, root, right)  traversal of the tree"""
        # self.draw()
        print('Inorder traversal: ', end=' ')  # end=' ' avoid the newline
        self._inorder(self._root)
        print()

    def _inorder(self, node: BinaryNode) -> None:
        """prints the inorder (left, root, right) traversal of the subtree
        than hangs from node"""
        if node is not None:
            self._inorder(node.left)
            print(node.elem, end=' ')  # end=' ' avoid new line
            self._inorder(node.right)

    def inorder_list(self) -> list:
        """returns a list with the inorder traversal of the tree"""
        # self.draw()
        result = []
        self._inorder_list(self._root, result)
        return result

    def _inorder_list(self, node: BinaryNode, in_list: list) -> None:
        """populates in_list with the inorder traversal of the subtree node"""
        if node is not None:
            self._postorder_list(node.left, in_list)
            in_list.append(node.elem)
            self._postorder_list(node.right, in_list)

    def level_order(self) -> None:
        """prints the level order of the tree. O(n)"""
        if self._root is None:
            print('tree is empty')
        else:
            print("Level order: ", end= ' ')  # avoid the new line

            # we can use SList with tail and head
            list_nodes = SList()
            list_nodes.add_last(self._root)
            while len(list_nodes) > 0:  # loop will be executed the size of tree: n
                current = list_nodes.remove_first()
                print(current.elem, end=' ')
                if current.left is not None:
                    list_nodes.add_last(current.left)  # O(1)
                if current.right is not None:
                    list_nodes.add_last(current.right)  # O(1)

            print()

    def level_order_list(self) -> list:
        """prints the level order of the tree. O(n)"""
        result = []
        if self._root is not None:
            # we can use SList with tail and head
            list_nodes = SList()
            list_nodes.add_last(self._root)

            while len(list_nodes) > 0:  # loop will be executed the size of tree: n
                current = list_nodes.remove_first() # O(1)
                result.append(current.elem)
                if current.left is not None:
                    list_nodes.add_last(current.left)  # O(1)
                if current.right is not None:
                    list_nodes.add_last(current.right)  # O(1)

        return result

    def depth(self, node):
        """ returns the depth of the node; this is the length from
        the root to the node"""
        depth_level = None

        if self._root is None:
            print('Error: the tree is empty')
        else:
            # we can use SList with tail and head
            depth_level = 0

            list_nodes = SList()
            list_nodes.add_last(self._root)

            while len(list_nodes) > 0:  # loop will be executed the size of tree: n
                current = list_nodes.remove_first() # O(1)
                if current == node:
                    return depth_level
                if current.left is not None and node.elem < current.elem:
                    list_nodes.add_last(current.left)  # O(1)
                if current.right is not None and node.elem > current.elem:
                    list_nodes.add_last(current.right)  # O(1)
                depth_level += 1

        print('Not found ', node.elem)
        return None

    def draw(self) -> None:
        """function to draw a tree. """
        if self._root:
            self._draw('', self._root, False)
        else:
            print('tree is empty')
        print('\n\n')

    def _draw(self, prefix: str, node: BinaryNode, is_left: bool) -> None:
        if node is not None:
            self._draw(prefix + "     ", node.right, False)
            print(prefix + "|-- " + str(node.elem))
            self._draw(prefix + "     ", node.left, True)



"""Binary search tree, arbol binario de busqueda, remove e insert"""
class BinarySearchTree(BinaryTree):

    def search(self, elem: object) -> BinaryNode:
        """Returns the node whose elem is elem"""
        return self._search(self._root, elem)

    def _search(self, node: BinaryNode, elem: object) -> BinaryNode:
        """Recursive function"""
        if node is None or node.elem == elem:
            return node
        elif elem < node.elem:
            return self._search(node.left, elem)
        elif elem > node.elem:
            return self._search(node.right, elem)

    def searchit(self, elem: object) -> BinaryNode:
        """iterative function"""
        node = self._root
        while node:
            if node.elem == elem:
                # we have found it!!! we can return it and leave the function
                return node

            if elem < node.elem:
                node = node.left
            else:
                node = node.right
        return node

    def insert(self, elem: object) -> None:
        self._root = self._insert(self._root, elem)

    def _insert(self, node: BinaryNode, elem: object) -> BinaryNode:
        if node is None:
            return BinaryNode(elem)

        if node.elem == elem:
            print('Error: elem already exist ', elem)
            return node

        if elem < node.elem:
            node.left = self._insert(node.left, elem)
        else:
            # elem>node.elem
            node.right = self._insert(node.right, elem)
        return node

    def insert_iterative(self, elem: object) -> None:
        """iterative version of insert"""
        if self._root is None:
            self._root = BinaryNode(elem)  # if tree is empty, new node will be the root
            return  # we can leave!!!

        node = self._root  # to search the place
        not_exist = True
        while not_exist and node:
            if elem < node.elem:
                if node.left is None:  # this is the place to insert it
                    node.left = BinaryNode(elem)
                    not_exist = False
                else:
                    node = node.left

            elif elem > node.elem:
                if node.right is None:  # this is the place to insert it
                    node.right = BinaryNode(elem)
                    not_exist = False
                else:
                    node = node.right

            else:  # elem == node.elem
                print('duplicate elements not allowed!!')
                not_exist = False

    def _minimum_node(self, node: BinaryNode) -> BinaryNode:
        """returns the  node with the smallest elem
        in the subtree node.
        This is the node that is furthest to the left"""
        min_node = node
        while min_node.left is not None:
            min_node = min_node.left
        return min_node

    def remove(self, elem: object) -> None:
        # update the root with the new subtree after remove elem
        self._root = self._remove(self._root, elem)

    def _remove(self, node: BinaryNode, elem: object) -> BinaryNode:
        """It recursively searches the node. When the node is
        found, the node has to be removed"""
        if node is None:
            print(elem, ' not found')
            return node

        if elem < node.elem:
            node.left = self._remove(node.left, elem)
        elif elem > node.elem:
            node.right = self._remove(node.right, elem)
        else:
            # node.elem == elem, node is the node to remove!!!
            if node.left is None and node.right is None:
                # Case 1: node is a leave
                return None

            # Case 2: node only has a child, so the function has to return it
            if node.left is None:
                # It only has the right child
                return node.right

            elif node.right is None:
                # It only has the left child
                return node.left
            else:
                # Case 3: node.left!=None and node.right!=None
                # we search the smallest node from its right child
                successor = self._minimum_node(node.right)
                # we replace elem with the elem of the successor
                node.elem = successor.elem
                # now, we have to remove successor from the right child
                node.right = self._remove(node.right, successor.elem)

        return node


"""Problemas de arboles"""
from bst import BinarySearchTree
from bst import BSTNode


class BST2(BinarySearchTree):
    def minimum(self) -> object:
        """returns the smallest key of the tree. What is its temporal complexity?"""
        # Complexity: O(log n)
        if self._root is None:
            print('tree is empty')
            return None

        node = self._root
        while node.left:
            node = node.left

        return node.elem

    def minimum_rec(self) -> object:
        """recursive function to return the smallest elem"""
        return self._minimum_rec(self._root)

    def _minimum_rec(self, node: 'BSTNode') -> object:
        if node is None:
            return None  # base case
        elif node.left is None:
            return node.elem  # base case
        else:
            return self._minimum_rec(node.left)  # recursive case

    def maximum(self) -> object:
        """returns the greatest elem of the tree. What is its temporal complexity?"""
        # Complexity: O(log n)
        if self._root is None:
            print('tree is empty')
            return None

        node = self._root
        while node.right:
            node = node.right

        return node.elem

    def maximum_rec(self) -> object:
        """recursive function that returns the largest object"""
        return self._maximum_rec(self._root)

    def _maximum_rec(self, node: 'BSTNode') -> object:
        if node is None:
            return None  # base case
        elif node.right is None:
            return node.elem  # base case
        else:
            return self._maximum_rec(node.right)  # base recursive

    def sum_elems(self) -> object:
        """ returns the sum of all its elems. What is its temporal complexity?"""
        # Complexity: O(n), where n is the size of the tree.
        # The function has to visit all the nodes of the tree.
        return self._sum_elems(self._root)

    def _sum_elems(self, node: 'BSTNode') -> object:
        if node:
            return node.elem + self._sum_elems(node.left) + self._sum_elems(node.right)
        else:
            return 0
    """problema de arboles util"""
    def prints10(self) -> None:
        """prints the elems of those nodes whose grandparents' elems are multiply of 10
        What is its temporal complexity"""
        # Complexity: O(n), where n is the size of the tree.
        # The function has to visit all the nodes of the tree.
        self._prints10(self._root, None, None)

    def _prints10(self, node: 'BSTNode', parent: 'BSTNode', grand: 'BSTNode') -> None:
        if node:
            self._prints10(node.left, node, parent)
            if grand and grand.elem % 10 == 0:
                print(node.elem, end=' ')
            self._prints10(node.right, node, parent)

    def _maximum_node(self, node: 'BSTNode') -> 'BSTNode':
        """returns the node with the maximum elem in the subtree node.
        This is the node that is furthest to the right
        """
        max_node = node
        while max_node.right is not None:
            max_node = max_node.right
        return max_node

    def _remove(self, node: 'BSTNode', elem: object) -> 'BSTNode':
        if node is None:
            return None

        if elem < node.elem:
            node.left = self._remove(node.left, elem)
        elif elem > node.elem:
            node.right = self._remove(node.right, elem)
        else:
            # elem == node.elem
            if node.left is None and node.right is None:
                # node is a leave
                node = None
            elif node.left is None:  # only has the right child
                return node.right
            elif node.right is None:  # only has the left child
                return node.left
            else:  # elem == node.elem
                predecessor = self._maximum_node(node.left)
                print('predecessor: ', predecessor.elem)
                node.elem = predecessor.elem
                node.left = self._remove(node.left, predecessor.elem)

        return node

    def fe_size(self, elem: object) -> int:
        """gives an elem, and returns the size balance factor of
        its node """
        node = self.search(elem)
        return self._fe_size(node)

    def _fe_size(self, node: 'BSTNode') -> int:
        """returns the size balance factor of the input node"""
        if node is None:
            return 0
        else:
            return abs(self._size(node.left) - self._size(node.right))

    def is_size_balanced(self) -> bool:
        """return True if the tree is size balanced"""
        return self._is_size_balanced(self._root)

    def _is_size_balanced(self, node: 'BSTNode') -> bool:
        """returns True if the node is size balanced;
        a node is balanced if its size factor is <=1 and
        its two children are size balanced"""
        if node:
            return self._fe_size(node) <= 1 and \
                   self._is_size_balanced(node.left) and \
                   self._is_size_balanced(node.right)
        else:
            return True

    def fe_height(self, elem: object) -> int:
        """gives an elem, and returns the height balance factor of
        its node """
        node = self.search(elem)
        return self._fe_height(node)

    def _fe_height(self, node: 'BSTNode') -> int:
        """returns the height balance factor of the input node"""
        if node is None:
            return 0
        else:
            return abs(self._height(node.left) - self._height(node.right))

    def is_height_balanced(self) -> bool:
        """return True if the tree is height balance, that is,
        if its root is height balanced"""
        return self._is_height_balanced(self._root)

    def _is_height_balanced(self, node: 'BSTNode') -> bool:
        """return True if the node is balanced, False e.o.c
        A node is balanced if its height balance <=1 and
        its two children are height balanced"""
        if node:
            return self._fe_height(node) <= 1 and \
                   self._is_height_balanced(node.left) and \
                   self._is_height_balanced(node.right)
        else:
            return True
"""Arboles examenes"""

"""nodos no hojas, ordenados"""
def getNonLeaves(self):
    """returns a list with the keys of the nodes that are not leaves"""
    result=[]
    self._getListNonLeaves(self.root,result)
    return result

def _getListNonLeaves(self,node,lst_nonleaves):
    if node!=None:
        self._getListNonLeaves(node.right,lst_nonleaves)
        if node.left!=None or node.right!=None:
            lst_nonleaves.append(node.elem)
        self._getListNonLeaves(node.left,lst_nonleaves)
        
"""nodos primos"""
def checkCousins(self, a,b):
     primos = None
     nodeA = self.find(a)
     nodeB = self.find(b)
     if nodeA == None or nodeB == None:
         primos = False
     elif self.depth(nodeA) == self.depth(nodeB):
         if nodeA.parent == nodeB.parent:
             primos = False
         elif nodeA.parent.parent == nodeB.parent.parent:
             primos = True
         else:
             return False
     else:
         primos = False
     return primos

"""minimo ascediente comun"""
def lwc(self, a,b):
     nodeA = self.find(a)
     nodeB = self.find(b)
       
     if nodeA is None or nodeB is None:
         return None
     return self._lwc(self.root, nodeA, nodeB)

def _lwc(self, node, nodeA, nodeB):
     if nodeA.elem<node.elem and nodeB.elem<node.elem:
         return self._lwc(node.left, nodeA, nodeB)
     elif nodeA.elem>node.elem and nodeB.elem>node.elem:
         return self._lwc(node.right, nodeA, nodeB)
         
     return node.elem  
"""Count pairs"""
class BST(BinarySearchTree):

    def countPairs(self,otherTree,k):
        if otherTree==None:
            return 0

        if self._root==None:
            return 0

        return self._countPairs(self._root,otherTree,k)
        
    def _countPairs(self, node, otherTree, k):
        if node==None:
            return 0

        result=0
        if otherTree.find(k-node.key):
            #si el otro árbol contiene una key igual a x-node.key, eso significa, que
            #ya hemos encontrado un par
            result=1
            
        #ahora tendremos que seguir buscando pares por la izquierda y por la derecha    
        result+=self._countPairs(node.left,otherTree,k)+self._countPairs(node.right,otherTree,k)
        return result

"""------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------"""
"""Grafos"""
class AdjacentVertex:
    """This class allows us to represent a tuple with an adjacent vertex
    and the weight associated (by default 1, for non-unweighted graphs)"""
    def __init__(self,vertex,weight=None):
        self._vertex=vertex
        self._weight=weight
    
    def __str__(self):
        if self._weight!=None:
            return '('+str(self._vertex)+','+str(self._weight)+')'
        else:
            return str(self._vertex)



class Graph():
    def __init__(self,vertices,directed=True):
        """We use a dictionary to represent the graph
        the dictionary's keys are the vertices
        The value associated for a given key will be the list of their neighbours.
        Initially, the list of neighbours is empty"""
        self._vertices={}
        for v in vertices:
            self._vertices[v]=[]
        self._directed=directed
    
    def addEdge(self, start, end, weight=None):
        if start not in self._vertices.keys():
            print(start,' does not exist!')
            return
        if end not in self._vertices.keys():
            print(end,' does not exist!')
            return
        
        #adds to the end of the list of neigbours for start
        self._vertices[start].append(AdjacentVertex(end,weight))

        if self._directed==False:
            #adds to the end of the list of neigbours for end
            self._vertices[end].append(AdjacentVertex(start,weight))

    def containsEdge(self, start, end):
        if start not in self._vertices.keys():
            print(start,' does not exist!')
            return 0
        if end not in self._vertices.keys():
            print(end,' does not exist!')
            return 0

        #we search the AdjacentVertex whose v is end
        for adj in self._vertices[start]:
            if adj._vertex==end:
                if adj._weight!=None:
                    return adj._weight
                else:
                    return 1 #unweighted graphs
        return 0  #does not exist

    def removeEdge(self,start,end):
        if start not in self._vertices.keys():
            print(start,' does not exist!')
            return
        if end not in self._vertices.keys():
            print(end,' does not exist!')
            return

        #we must look for the adjacent AdjacentVertex (neighbour)  whose vertex is end, and then remove it
        for adj in self._vertices[start]:
            if adj._vertex==end:
                self._vertices[start].remove(adj)
        if self._directed==False:
            #we must also look for the AdjacentVertex (neighbour)  whose vertex is end, and then remove it
            for adj in self._vertices[end]:
                if adj._vertex==start:
                    self._vertices[end].remove(adj)
  
    def __str__(self):
        result=''
        for v in self._vertices:
            result+='\n'+str(v)+':'
            for adj in self._vertices[v]:
                result+=str(adj)+"  "
        return resul

"""recorridos de grafos"""


class Graph2(Graph):

    def bfs(self):
        """This functions prints all vertices of the graph by BFS traversal"""
        print('bfs traversal:')
        # Mark all the vertices as not visited 
        visited={}
        for v in self._vertices.keys():
            visited[v]=False

        for v in self._vertices.keys():
            if visited[v]==False:
                self._bfs(v,visited)

    # Function to print a BFS of graph 
    def _bfs(self, v,visited): 
        """This functions obtains the BFS traversal from the vertex 
        whose index is indexV."""
        
        # Create a queue for BFS. It will save the indices of vertices to visit
        queue = [] 
        #mark the source vertex as visited 
        visited[v] = True
        # and enqueue it 
        queue.append(v)
        
        while queue: 
            # Dequeue an index from queue and print its corresponding vertex(label)
            s = queue.pop(0) 
            #print (s, end = " ") 
            #we print the vertex, so we need to get its label
            print (s, end = " ") 

            # Get all adjacent vertices of the dequeued index. 
            # If an adjacent vertex has not been visited, 
            # then mark it visited and enqueue it 
            for adj in self._vertices[s]: 
                if visited[adj._vertex] == False: 
                    queue.append(adj._vertex) 
                    visited[adj._vertex] = True

  # The function to do DFS traversal. It uses 
  # recursive _dfs() 
    def dfs(self): 
        """This function prints all vertices of the graph by the DFS traversal."""
        
        print('dfs traversal:')
        # Mark all the vertices as not visited 
        visited={}
        for v in self._vertices.keys():
            visited[v]=False
    
        for v in  self._vertices.keys():
            if visited[v]==False:
              self._dfs(v, visited)
        print() 
    
    def _dfs(self, v, visited): 
        """This funcion prints the DFS traversal from the vertex whose index is indexV"""
        # Mark the current node as visited and print it 
        visited[v] = True
        #print(v, end = ' ') 
        #Instead of printing the index, we have to print its label
        print(v,end=' ')
        # Recur for all the vertices  adjacent to this vertex 
        for adj in self._vertices[v]: 
          if visited[adj._vertex] == False: 
            self._dfs(adj._vertex, visited)

"""Dijkstra"""
import sys
class GraphDijkstra(Graph):

    def minDistance(self, distances, visited): 
        """This functions returns the vertex (index) whose associated value in
        the dictionary distances is the smallest value. We 
        only consider the set of vertices that have not been visited"""
        # Initilaize minimum distance for next node 
        min = sys.maxsize 

        #returns the vertex with minimum distance from the non-visited vertices
        for vertex in self._vertices.keys(): 
            if distances[vertex] <= min and visited[vertex] == False: 
                min = distances[vertex] #update the new smallest
                min_vertex = vertex      #update the index of the smallest
    
        return min_vertex 



    def dijkstra(self, origin): 
        """"This function takes a vertex v and calculates its mininum path 
        to the rest of vertices by using the Dijkstra algoritm"""  
        
        #visisted is a dictionary whose keys are the verticies of our graph. 
        #When we visite a vertex, we must mark it as True. 
        #Initially, all vertices are defined as False (not visited)
        visited={}
        for v in self._vertices.keys():
            visited[v]=False

        #this dictionary will save the previous vertex for the key in the minimum path
        previous={}
        for v in self._vertices.keys():
            #initially, we defines the previous vertex for any vertex as None
            previous[v]=None


        #This distance will save the accumulate distance from the  
        #origin to the vertex (key)
        distances={}
        for v in self._vertices.keys():
            distances[v]=sys.maxsize


        #The distance from origin to itself is 0
        distances[origin] = 0
        
        for n in range(len(self._vertices)): 
            # Pick the vertex with the minimum distance vertex.
            # u is always equal to origin in first iteration 
            u = self.minDistance(distances, visited) 

            visited[u] = True
            
            # Update distance value of the u's adjacent vertices only if the current  
            # distance is greater than new distance and the vertex in not in the shotest path tree 
            
            #we must visit all adjacent vertices (neighbours) for u
            for adj in self._vertices[u]: 
                i=adj._vertex
                w=adj._weight
                if visited[i]==False and distances[i]>distances[u]+w:
                    #we must update because its distance is greater than the new distance
                    distances[i]=distances[u]+w   
                    previous[i]=u       
    
        return distances, previous
"""Dijsktra minimunPath"""
    def minimumPath(self, start, end):
        """returns the shortest path from start to end and its distance"""
        print("Mininum path from ",start, " to ", end)
        
        if start not in range(len(self.vertices)):
           print(start, " is not a vertex!!!")
           return None, None

        if end not in range(len(self.vertices)):
           print(end, " is not a vertex!!!")
           return None, None

            
        distances,previous=self.dijkstra(start)
        if distances[end]==math.inf:
            print("There is not path from {} to {}".format(start,end))
            return None, math.inf

        minimum_path=[]
        prev=previous[end]
        while prev!=None:
            minimum_path.insert(0,prev)
            prev=previous[prev]

        minimum_path.append(end) 

        return minimum_path, distances[end]
    
"""Dijsktra minimo 2 de distancia"""
def getSuggestions(self, person, minjumps): 
    """"This function takes a person and a minimum number of jumps minjumps and returns a list with all the 'persons' 
         connected to person by at least minjunmps""" 
    distances,previous=self.dijkstra(person)
    result=[]
    for v in distances.keys():
        if distances[v]<sys.maxsize and distances[v]>=minjumps:
            result.append(v)

    return result
"""Strongly connected"""
class MyGraph:
    def __init__(self,n):
        
    	self.vertices={}
    	for i in range(n):
    		self.vertices[i]=[]
    def addConnection(self,i,j):
    	if i not in self.vertices.keys():
    		return
    	if j not in self.vertices.keys():
    		return
    	self.vertices[i].append(j)
    def isStronglyConn(self):
        
        for i in self.vertices.keys():
            visited=[]
            L=[]            
            self._depth(i,visited,L)
            if len(self.vertices)!=len(L):
                return False 
        return True    
    def _depth(self,v,visited,L):
        if v not in visited:
            visited.append(v)
            L.append(v)
            for j in self.vertices[v]:
                self._depth(j,visited,L)
        
"""----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------"""    
"""Divide y vencerás"""
"""enontrar el mayor numero en una lista"""
def findMax(A):
    """returns the greatest element of A(min para el mínimo)"""
    #A none or A=[]
    if A==None or len(A)==0:
        return None

    #base case
    if len(A)==1:
        return A[0]

    #Recursive case
    #dividir
    m=len(A)//2
    part1=A[0:m]
    part2=A[m:]

    #vencer
    mayor1=findMax(part1) #el mayor del array part1
    mayor2=findMax(part2)  #el mayor del array part2
    #combinar
    return max(mayor1,mayor2)

def findMax2(A):
    if A!=None and len(A)>0:
        return _findMax(A,0,len(A)-1)
    else:
        return None

def _findMax(A,start,end):
    if start==end:
        return A[start]
    else:
        mid=(start+ end)//2
        max1=_findMax(A,start,mid)
        max2=_findMax(A,mid+1,end)
        return max(max1,max2)
"""Devuelve numero par y numero impar mas pequeño"""
def findLowestEvenOdd(A):
    """returns the lowest even and lowest odd"""
    if A==None or len(A)==0:
        return None, None

    if len(A)==1:
        if A[0]%2==0:
            return A[0],None
        else:
            return None,A[0]

    m=len(A)//2
    part1=A[0:m]
    part2=A[m:]

    even1,odd1=findLowestEvenOdd(part1)
    even2,odd2=findLowestEvenOdd(part2)


    if even1!=None and even2!=None:
        even=min(even1,even2)
    elif even1!=None:
        even=even1
    else:
        even=even2


    if odd1!=None and odd2!=None:
        odd=min(odd1,odd2)
    elif odd1!=None:
        odd=odd1
    else:
        odd=odd2

    return even,odd

"""Devuele suma de multiplos de 5 suma de un array suma de una lista """
def sumMultiply5(A):
    if A==None or len(A)==0:
        return None, None

    if len(A)==1:
        if A[0]%5==0:
            return A[0]
        else:
            return 0

    m=len(A)//2
    part1=A[0:m]
    part2=A[m:]

    sum1=sumMultiply5(part1)
    sum2=sumMultiply5(part2)
    return sum1+sum2
"""Busqueda binaria"""
def binarySearch(A,x):
    """A is a sorted array. 
    It returns True if x is found, False eoc."""
    if A==None:
        return False
        
    #base case
    if len(A)==0:
        return False
    #recursive case
    m=len(A)//2

    if x==A[m]:
        return True

    if x<A[m]:
        return binarySearch(A[0:m],x)

    if x>A[m]:
        return binarySearch(A[m+1:],x)
"""con una lista ordenada y un valor x, devuelve el indice de x en la lista"""
def binarySearch(A,x,start=0,end=len(A)-1):
    """returns the index of x in A. """
    #base case
    if A==None or len(A)==0:
        return -1
    #recursive case

    m=(start+end)//2
    if x==A[m]:
        return m

    if x<A[m]:
        return binarySearch(A,x,start,m-1)
    if x>A[m]:
        return binarySearch(A,x,m+1,end)

"""Sumar listas, dado una lista de strings, devuelve los strings de longitud mayor que 2"""
def getWordsLength2(words):
    if words==None or len(words)==0:
        return []

    if len(words)==1:
        w=words[0]
        if len(w)<=2:
            return [w] 
        else:
            return []

    m=len(words)//2
    part1=words[:m]
    part2=words[m:]

    result1=getWordsLength2(part1)
    result2=getWordsLength2(part2)
    
    return result1+result2

"""Palabra de mayor longitud"""
def longestWord(words):
    if words==None or len(words)==0:
        return None

    if len(words)==1:
        return words[0]

    m=len(words)//2
    part1=words[:m]
    part2=words[m:]
    
    word1=longestWord(part1)
    word2=longestWord(part2)

    if word1==None and word2==None:
        return None
    elif word1==None:
        return word2
    elif word2==None:
        return word1
    else:
        if len(word1)>=len(word2):
            return word1
        else:
            return word2
"""Devuelve la ultima mayuscula"""
def lastUpper(w):
    if len(w) == 0:
        return None
    last = w[len(w) - 1]
    if last.isupper():
        return last
    return lastUpper(w[:len(w)-1])
    
"""cuenta las veces que aparece una letra en una palabra"""
def count(s,c):
    if len(s)==0 or s==None:
        return 0
    if len(s)==1:
        if s[0]==c:
            return 1
        else:
            return 0
    mitad = len(s)//2
    return count(s[:mitad], c) + count(s[mitad:], c)
        
"""Devuelve todas las posiciones de x en la lista"""
def getIndices(data,x):
    result = []
    if len(data)==0:
        return []
    return _getIndices(data, x, 0, len(data)-1,[])

def _getIndices(data,x,start, end,result):
    if start<=end:
        if len(data)==1:
            result.append(0)
            return result
        mitad = (start + end)//2
        _getIndices(data,x, start, mitad -1, result)
        if x == data[mitad]:
            result.append(mitad)
        _getIndices(data, x, mitad +1, end,result)
    
    return result

"""Mergesort merge sort"""

def merge(lista1,lista2):
    #lsita1 y lista2 están ordenadas!!!
    #devolver la lista ordenada
    result=[]
    i=0 #lista 1
    j=0 #lista 2

    while i<len(lista1) and j<len(lista2):
        if lista1[i]<=lista2[j]:
            result.append(lista1[i])
            i+=1
        else: #lista1[i]>lista2[j]
            result.append(lista2[j])
            j+=1

    while i<len(lista1):
        result.append(lista1[i])
        i+=1

    while j<len(lista2):
        result.append(lista2[j])
        j+=1

    return result

def mergesort(A):
    """returns a sorted array"""
    #Casos Bases

    if A==None or len(A)<=1:
        return A
    else:
        #dividir
        mid=len(A)//2
        part1=A[0:mid]
        part2=A[mid:]

        sort1=mergesort(part1)
        sort2=mergesort(part2)

        #part1 y part2 van a estar ordenadas

        return merge(sort1,sort2)
    
"""MergeSort listas enlazadas"""
def split(self):
    """splits the list in a half and returns the two parts as two doubly linked lists
    Complexity O(n)"""

    left=DList2()
    node=self._head
    for i in range(len(self)//2):
        left.addLast(node.elem)
        node=node.next

    right=DList2()
    for i in range(len(self)//2,len(self)):
        right.addLast(node.elem)
        node=node.next

    return left, right

@staticmethod
def merge(list1, list2):
    newList=DList()

    node1=list1._head
    node2=list2._head
    
    while node1 and node2:
        if node1.elem <= node2.elem:
            newList.addLast(node1.elem)
            node1=node1.next
        else:
            newList.addLast(node2.elem)
            node2=node2.next

    while node1:
        newList.addLast(node1.elem)
        node1=node1.next

    while node2:
        newList.addLast(node2.elem)
        node2=node2.next


    return newList
"""Quicksort"""
def quicksort(A):
    _quicksort(A,0,len(A)-1)
    
    
def _quicksort(A, left, right):
    i = left
    j = right
    
    m=(left + right) // 2
    
    p = A[m] # pivot element in the middle
    
    while i <= j:
        while A[i] < p: 
          i += 1

        #estoy en un i cuyo valor es mayor que p

        while A[j] > p: 
          j -= 1

        #llego un j cuyo valor es menor que p

        if i <= j: # swap 
            if i < j:
                A[i], A[j] = A[j], A[i]

            i += 1
            j -= 1

    if left < j: # sort left list
        _quicksort(A, left, j)
    if i < right: # sort right list
        _quicksort(A, i, right)

"""Quicksort pivote primer elemento pivote"""
def partition(A):

    lower=[]
    greater=[]
    p=A[0] #the pivot is the first element
    
    for i in range(1, len(A)):
        if A[i]<p:
            lower.append(A[i])
        else:
            greater.append(A[i])
            
    return (lower, p, greater)

def quicksort_first(A):
    if len(A)<2:
        return A

    lower, p, greater=  partition(A) 
    
    return quicksort_first(lower)+[p]+quicksort_first(greater)

"""Quicksort pivote ultimo elemento pivote"""
def partition(A):

    lower=[]
    greater=[]
    p=A[-1] #the pivot is the last element
    
    for i in range(0, len(A)-1):
        if A[i]<p:
            lower.append(A[i])
        else:
            greater.append(A[i])
            
    return (lower, p, greater)

def quicksort_last(A):
    if len(A)<2:
        return A

    lower, p, greater=  partition(A) 
    
    return quicksort_last(lower)+[p]+quicksort_last(greater)

"""quicksort pivote random pivote"""
import random
def quicksortRand(A):
    _quicksortRand(A,0,len(A)-1)
    
def _quicksortRand(A, left, right):
    
    i,j=left,right
    p = A[random.randint(left,right)] # pivot is random element
    
    while i <= j:
        while A[i] < p: 
          i += 1
        while A[j] > p: 
          j -= 1
        if i <= j: # swap 
            A[i], A[j] = A[j], A[i]
            i += 1
            j -= 1

    if left < j: # sort left list
        _quicksortRand(A, left, j)
    if i < right: # sort right list
        _quicksortRand(A, i, right)
"""quicksort lista doble quicksort listas dobles"""
class DList2(DList):
    
    def quicksortDL(self):
        self._quicksortDL(0,len(self)-1)   #los parámetros son las distancias al principio y final de la lista
        
    def _quicksortDL(self,left,right):
        
        i=left
        j=right
        m=(i+j)//2
        
        #first  será el primer elemento del intervalo a ordenar
        first=self._head
        for n in range(i):
            first=first.next
        #print(first.elem)    
        #mid  será el elemento pivote del intervalo a ordenar
        mid=self._head
        
        for r in range(m):
            mid=mid.next
            
           
        x=mid.elem #x es el valor del elemento pivote
        #last será el último elemento del intervalo a ordenar
        #print(mid.elem)

        last=self._head   
        for s in range(j):
            last=last.next
                
        while i<=j:
            while first.elem<x:
                first=first.next
                i+=1
                   
            while last.elem>x:
                last=last.prev
                j-=1
                   
            if i<=j:
   
                temp=first.elem
                first.elem=last.elem
                last.elem=temp
                first=first.next
                i+=1
                last=last.prev
                j-=1
 
        if left<j:
            self._quicksortDL(left,j)
        if   i<right:
            self._quicksortDL(i,right)

