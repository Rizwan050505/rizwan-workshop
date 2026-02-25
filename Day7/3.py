class Stack:
    def __init__(self):
        self.stack = []
        
    def push(self,value):
        if not self.stack:
            self.stack.append([value,value])
        else:
            min = self.stack[-1][1]
            if min<value:
                self.stack.append([value, min])
            else:
                self.stack.append([value, value])
    def get_min(self):
        print(f'Minimum of stack  = {self.stack[-1][1]}')
        
s1=Stack()
s1.push(10)
s1.push(20)
s1.push(30)
s1.push(40)
s1.push(50)
s1.push(10)
s1.push(70)
s1.get_min()