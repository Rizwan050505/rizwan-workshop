class Node:
    def __init__(self,data):
        self.prev = None
        self.data = data
        self.next = None
        
        
class Doublelist:
    def __init__(self):
        self.head =None
        self.tail = None
        
    def insert(self,data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            
        else:
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node
            
    def display_forward(self):
        # print('-----------------------------------------------')
        # print("*************  For Forward  *******************")
        # print('-----------------------------------------------')
        current  = self.head
        while current is not None:
            print(current.data, end= '-->')
            current = current.next
        print()
        # print('-----------------------------------------------')
        # print("**************  For Reverse *******************")
        # print('-----------------------------------------------')
        
        
    def display_reverse(self):
        current  = self.tail
        while current is not None:
            print(current.data, end= '<--')
            current = current.prev
        print()
        # print('-----------------------------------------------')
        
    def Remove(self):
        if self.head is None:
            print(" Double linkedlist Empty")
        if self.head ==  self.tail : 
            self.head = None
            self.tail = None
        else:
            self.head = self.head
            self.head.prev =None 
        print('Removed First Element : ',self.head.data) 
        
           
    def Remove_last(self):
        if self.head is None:
            print(" Double linkedlist Empty")
        if self.head ==  self.tail : 
            self.head = None
            self.tail = None
        else:
            
            print('Removed Last Element : ',self.tail.data)
            self.tail = self.tail.prev
            self.tail.prev =None  
            
                
    def rm(self,value):
        if self.head is None:
            print(" Double linkedlist Empty")
        if self.head ==  self.tail : 
            self.head = None
            self.tail = None
        else:
            current = self.head
            while current is not None:
                if current.data == value:
                    print('Removed  Element : ',value)
                    current.prev.next = current.next
                    current.next.prev = current.prev
                    break
                else:
                    current = current.next
        
    
    
dl = Doublelist()
dl.insert(10)  
dl.insert(20)    
dl.insert(30)    
dl.insert(40)    
dl.insert(50)    
dl.insert(60) 
dl.insert(70) 
dl.display_forward()
dl.display_reverse() 
dl.rm(50)
dl.Remove_last()
dl.Remove()
dl.display_forward()
# dl.display_reverse() 