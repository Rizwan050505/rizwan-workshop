dict = {}
odd = 0
even = 0

text =input('enter a string  :')

for a in text : 
    if a not in dict:
        dict[a] = 1
        
    else:
        dict[a]+=1
print(dict)
for count in dict.values():
    if(count%2 !=0):odd=odd+1
    
if odd>1: print ('Not Palindrom')
else : print("palindrom")
        