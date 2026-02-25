class Node:
    def __init__(self, value):
        self.value = value
        self.left =None
        self.right =None
        
        
        
class BinaryTree:
    def __init__(self, *value):
        self.root =None
        self.level = 0
        
        for a in value:
            self.root = self.add_node(self.root,a)
    
    def add_node(self,node,value):
        if node is None:
            return Node(value)
        
        if value > node.value:
            node.right = self.add_node(node.right , value)
        
        else:
            node.left = self.add_node(node.left,value)
            
        return node
    
    def print_node(self,node):
        if node:
            self.level = self.level +1
            self.print_node(node.right)
            print('  '* self.level,node.value)
            self.print_node(node.left)
            self.level = self.level -1
            
            
            
            
            
b1=BinaryTree(7,8,9,4,14,52,5,4,7,4,5,2,78)
b1.print_node(b1.root)
