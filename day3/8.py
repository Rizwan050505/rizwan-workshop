class Node:
    def __init__(self,data):
        self.data = data 
        self.next = None
        
class Linkedlist  :
    def __init__(self):
        self.head= None
        self.tail= None
        
    def insert(self,data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = self.tail.next
            
    def display(self):
        if self.head is None:
            print('Empty linked list !!!!!!!!!!!!!!')
            print("Length",0)
        else:
            i=1
            current = self.head
            while current is not None:
                print(current.data, end='->')
                current = current.next
                i=i+1
            print()
            print("Length = ",i)
         

    def first_remove(self):
        if self.head is None :
            print('Element not found !!!')
        elif self.head == self.tail:
            print('Removed Element : ',self.head.data)
            self.head = None            
            self.tail = None      
        else:
            print('Removed Element : ',self.head.data)
            self.head = self.head.next   
             
    def Last_remove(self):
        if self.head is None :
            print('Element not found !!!')
        elif self.head == self.tail:
            print('Removed Element : ',self.head.data)
            self.head = None            
            self.tail = None
        else:
            current = self.head
            while current.next.next is not None:
                print(current.data)
                current = current.next
             
            print('Removed elm : ',current.data)
            current.next = None
            self.tail =prev 
        
    def remove_data(self,value):
        if self.head is None :
            print('Empty')
        elif self.head == self.tail:
            print('Removed Element : ',self.head.data)
            self.head = None            
            self.tail = None
        else:
            prev=None
            current =self.head
            while current is not None:
                if current.data == value:
                    print('Element Removed',value)
                    prev.next =current.next
                    break
                else:
                    prev = current
                    current =current.next
                    
    
        
           
                
                
                
l1 = Linkedlist()
l1.insert(10)
l1.insert(20)
l1.insert(30)
l1.insert(40)
l1.insert(50)
l1.insert(60)
l1.remove_data(30)
l1.display()
# l1.Last_remove()
# l1.display()
