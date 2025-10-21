from graph import Graph
import random
import queue

class Graph2(Graph):
    def min_number_edges(self, start, end):
        if start not in self._vertices.keys() or end not in self._vertices.keys():
            print(start,'or', end, ' does not exist!')
            return 0
        if start == end:
            return 0
        visited = {}
        distance = {}
        for v in self._vertices:
            visited[v] = False
            distance[v] = 0
        Q = queue.Queue()
        distance[start] = 0

        Q.put(start)
        visited[start] = True
        while not Q.empty(): # O(n)
            x = Q.get() #elimina el primer elemento de la cola y lo almacena en x
            for i in self._vertices[x]: # O(n^2) recorre todos los vertices adyacentes a x
                if visited[i.vertex] == False: # O(1) comprobamos que no hayan sido visitados previamente
                    Q.put(i.vertex) 
                    visited[i.vertex] = True
                    distance[i.vertex] = distance[x] + 1          
        return distance[end]
   

    def transpose(self) -> 'Graph2':
        """ returns the transpose of the graph"""
        if not self._directed:
            return self
        transposed = Graph2(self._vertices.keys(), self._directed)
        for v in self._vertices:  # O(V)
            for adj in self._vertices[v]: # O(V+E)
                transposed.add_edge(adj.vertex, v, adj.weight)
                transposed.remove_edge(v, adj.vertex)
        return transposed
 

    def is_strongly_connected(self) -> bool:
        """ returns True if the graph is strongly connected,
        False otherwise"""      
        visited = []
        random_key = random.choice(list(self._vertices.keys()))
        self.dfs_visit(random_key, visited)       
        if len(visited) != len(self._vertices):
            return False
        elif not self._directed:    
            return True
        else:
            visited2 = []
            aux_graph = self.transpose() # O(V+E)
            aux_graph.dfs_visit(random_key, visited2)
            if len(visited2) != len(aux_graph._vertices):
                return False
            else:
                return True


    def dfs_visit(self, v: object, visited: list) -> None:
        """ performs a depth-first search from v,
        and adds the visited vertices to the list visited"""
        visited.append(v)
        for adj in self._vertices[v]:  # O(V+E)
            if adj.vertex not in visited:   # O(1)
                self.dfs_visit(adj.vertex, visited)