#QUE1
class student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    

    def get_avg(self):
        total = 0
        for val in self.marks:
            total += val
        avg = total / len(self.marks)
        print("hi", self.name, "your avg score is :", avg)


s1 = student("tony starc", [24, 69, 98])
s1.get_avg()



#QUE2
class account:
    def __init__(self, bal, acc):
        self.balance = bal
        self.account_no = acc

        #DEBIT METHOD
    def debit(self, ammount):
        self.balance -=ammount
        print("Rs.", ammount , "was debited")
        print("total balance=", self.get_balance())
        

         #CREDIT METHOD
    def credit(self,ammount):
        self.balance+=ammount
        print("Rs.", ammount , "was credited")
        print("total balance=", self.get_balance())

    def get_balance(self):
        return self.balance
    

acc1= account(100000, 12345)
acc1.debit(1000)
acc1.credit(500) 