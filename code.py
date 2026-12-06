# students = [
#     {"name": "Anil", "skills": "python, sql, git", "score": 78},
#     {"name": "Bhavya", "skills": "Python,Django", "score": 91},
#     {"name": "Charan", "skills": "html, css, python", "score": 55},
#     {"name": "Divya", "skills": "SQL, pandas", "score": 84}
# ]


# def skill_mapping(students):

#     result = {}

#     for student in students:

#         name = student["name"]

#         skills = student["skills"].split(",")

#         for skill in skills:

#             skill = skill.strip().lower()

#             if skill not in result:
#                 result[skill] = []

#             result[skill].append(name)

#     return result


# print(skill_mapping(students))

# students = [
#     {"name": "Anil", "skills": "python, sql, git", "score": 78},
#     {"name": "Bhavya", "skills": "Python,Django", "score": 91},
#     {"name": "Charan", "skills": "html, css, python", "score": 55},
#     {"name": "Divya", "skills": "SQL, pandas", "score": 84}
# ]
# top_students = [
#     student["name"]
#     for student in students
#     if student["score"] >= 75
# ]

# print(top_students)


# students = [
#     {"name": "Anil", "skills": "python, sql, git", "score": 78},
#     {"name": "Bhavya", "skills": "Python,Django", "score": 91},
#     {"name": "Charan", "skills": "html, css, python", "score": 55},
#     {"name": "Divya", "skills": "SQL, pandas", "score": 84}
# ]

# ranked_students = sorted(
#     students,
#     key=lambda student: student["score"],
#     reverse=True
# )

# for student in ranked_students:
#     print(student["name"], student["score"])


# class BankAccount:

#     # Constructor
#     def __init__(self, name, balance):
#         self.name = name
#         self.__balance = balance

#     # Deposit Method
#     def deposit(self, amount):

#         if amount > 0:
#             self.__balance += amount
#             print("Successfully Deposited:", amount)

#         else:
#             print("Invalid Deposit Amount")

#     # Withdraw Method
#     def withdraw(self, amount):

#         if amount <= 0:
#             print("Invalid Withdrawal Amount")

#         elif amount <= self.__balance:
#             self.__balance -= amount
#             print("Successfully Withdrawn:", amount)

#         else:
#             print("Insufficient Balance")

#     # Check Balance Method
#     def check_balance(self):
#         print("Account Holder:", self.name)
#         print("Available Balance:", self.__balance)


# # Create Object
# account = BankAccount("Anil", 5000)


# # Bank Menu
# while True:

#     print("\n===== BANK MANAGEMENT SYSTEM =====")
#     print("1. Deposit")
#     print("2. Withdraw")
#     print("3. Check Balance")
#     print("4. Exit")

#     choice = int(input("Enter your choice: "))

#     if choice == 1:

#         amount = float(input("Enter deposit amount: "))
#         account.deposit(amount)

#     elif choice == 2:

#         amount = float(input("Enter withdrawal amount: "))
#         account.withdraw(amount)

#     elif choice == 3:

#         account.check_balance()

#     elif choice == 4:

#         print("Thank you for using our bank!")
#         break

#     else:

#         print("Invalid Choice. Try Again.")


# Create Custom Exception

# class InsufficientBalanceError(Exception):
#     pass


# # Create BankAccount Class

# class BankAccount:

#     def __init__(self, balance):
#         self.__balance = balance

#     # Deposit Method
#     def deposit(self, amount):

#         if amount <= 0:
#             raise ValueError("Amount must be positive")

#         self.__balance += amount

#         print("Deposited:", amount)

#     # Withdraw Method
#     def withdraw(self, amount):

#         if amount <= 0:
#             raise ValueError("Amount must be positive")

#         if amount > self.__balance:
#             raise InsufficientBalanceError("Insufficient Balance")

#         self.__balance -= amount

#         print("Withdrawn:", amount)

#     # Display Balance
#     def display_balance(self):
#         print("Available Balance:", self.__balance)


# # Create Object

# account = BankAccount(5000)


# # Deposit Money
# try:
#     account.deposit(2000)

# except ValueError as e:
#     print("Error:", e)


# # Withdraw Money
# try:
#     account.withdraw(8000)

# except (ValueError, InsufficientBalanceError) as e:
#     print("Error:", e)


# # Display Balance
# account.display_balance()


# Parent Class
# class BankAccount:

#     def __init__(self, balance):
#         self.balance = balance

#     def deposit(self, amount):
#         self.balance += amount
#         print("Deposited:", amount)

#     def display_balance(self):
#         print("Available Balance:", self.balance)


# # Child Class
# class SavingsAccount(BankAccount):

#     def __init__(self, balance):
#         super().__init__(balance)

#     def withdraw(self, amount):
#         if self.balance - amount >= 1000:
#             self.balance -= amount
#             print("Withdrawn:", amount)
#         else:
#             print("Minimum balance of Rs.1000 must be maintained")


# # Creating Object
# account = SavingsAccount(5000)

# account.deposit(2000)
# account.withdraw(3000)
# account.display_balance()

# Parent Class
# class BankAccount:

#     def __init__(self, balance):
#         self.balance = balance

#     def deposit(self, amount):
#         if amount <= 0:
#             print("Error: Deposit amount must be positive.")
#             return

#         self.balance += amount
#         print("Deposited:", amount)

#         # Save successful transaction
#         with open("transactions.txt", "a") as file:
#             file.write(f"Deposited: Rs.{amount}\n")


# # Child Class