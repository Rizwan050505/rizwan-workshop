class Bank:
    def __init__(self,name,acct_no,amt=1000):
        self.name = name 
        self.acct_no = acct_no
        self.amt = amt
        self.trans = []
    def display(self):
        print('___________________________________')
        print('acct_no : ',self.acct_no)
        print('name : ',self.name)
        print('Balance :',self.amt)
        print('_________________________________')
        
        
    def credit(self,cr_amt):
        self.amt=self.amt + cr_amt
        self.trans.append(['CR',cr_amt])
        print(f'hey{self.name} amount credit with RS {cr_amt}')
        print(f'hey{self.name} Your total balance is RS {self.amt}')
        
    def Debit(self,dbt):
        if dbt>self.amt:
            print("Insufficient Balance!!!")
        else:
            self.amt= self.amt-dbt
            self.trans.append(['DB',dbt])
            print(f'hey{self.name} amount debited with RS {dbt}')
            print(f'hey{self.name} Your total balance is RS {self.amt}')
            
class Saving_Account(Bank):
    def __init__(self,name,acct_no,amt=5000,rate=0.5):
        super().__init__(name,acct_no,amt)
        self.rate = rate
        
    def add_interest(self):
        self.amt = self.amt+self.amt*self.rate
        self.amt = self.amt + intr
        print(f'interest added in your account {self.amt}')
        self.trans.append(['INT',intr])
        
        
        
acc1 = Bank('Rizzx',1001,50000)
acc1.display()
acc1.credit(1000)
acc1.Debit(1000)
print('Interest added in your account : ',5000)
        
