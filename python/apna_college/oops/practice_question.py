# # create a class Student and variable name store marks of 3 subjects

# class Student :
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks

#     def avg(self):
#         sum = 0
#         for val in self.marks:
#             sum += val
#             average = sum/3
#         print(f"hello {self.name} Your average score is {average}")


# s1 = Student("Raftaar",[99,98,97])
# s1.avg()





# question 2   create a account class and variable account balance , account number and create debit and credit mathod

class Account :
    def __init__(self,balance,acc_number):
        self.balance = balance 
        self.acc_number = acc_number

    #for debit
    def debit(self,amount):
        self.balance -= amount
        print(f"debit amount {amount} Rs")
        print(f"Balance in your account {self.get_amount()}")

    # for credit
    def credit(self,amount):
        self.balance += amount
        print(f"credit amount {amount} Rs")
        print(f"Balance in your account {self.get_amount()}")
    
    # get amount 
    def get_amount(self):
        return self.balance


account1 = Account(10000,48440437)
print(account1.balance)
account1.debit(500)
account1.credit(1000)