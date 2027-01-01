class Account:
    def __init__(self, acc_no, acc_pass):
        self.acc_no = acc_no
        #for keeping things private 
        self.__acc_pass = acc_pass

acc1= Account("12345", "abcde")
print(acc1.acc_no)
print(acc1.__acc_pass) #CANT ACCESS AS THIS IS PVT 