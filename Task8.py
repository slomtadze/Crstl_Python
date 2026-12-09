from dataclasses import dataclass

#1 ამოცანა 1
# შექმენი კლასი BankAccount, რომელსაც ექნება: 
# დახურული ატრიბუტები: __balance, __owner.
# მეთოდი deposit(amount) – თანხის დამატება
# მეთოდი withdraw(amount) – თანხის გამოტანა (არ უნდა გადავიდეს მინუსში).
# მეთოდი get_balance() – მხოლოდ წაკითხვისთვის.
# დაწერე კოდი ისე, რომ მომხმარებელს პირდაპირ __balance-ზე წვდომა არ ჰქონდეს.

# class BankAccount:
#     def __init__(self, balance, owner):
#         self.__balance = balance
#         self.__owner = owner    
#         pass
#     def deposit(self, amount):
#         self.__balance += amount
#         print(f"{self.__owner}: თქვენს ანგარიშზე დაემატა {amount} ლარი. ახალი ბალანსი: {self.__balance} ლარი.")

#     def withdraw(self, amount):
#         if self.__balance >= amount:
#             self.__balance -= amount    
#             print(f"{self.__owner}: {amount} ლარი გამოიტანე ანგარიშიდან. ახალი ბალანსი: {self.__balance} ლარი.")
#         else:
#             print("ანგარიშზე არ არის საკმარისი თანხა.")

#     def get_balance(self):
#         return self.__balance

# my_account = BankAccount(1000, "საბა")
# print(f"ანგარიშის ბალანსი: {my_account.get_balance()} ლარი.")
# my_account.deposit(500)
# print(f"ანგარიშის ბალანსი: {my_account.get_balance()} ლარი.")
# my_account.withdraw(200)
# print(f"ანგარიშის ბალანსი: {my_account.get_balance()} ლარი.")


#2 ამოცანა 2
# შექმენი კლასი ShoppingCart, რომელსაც ექნება:
# ატრიბუტი items (სიაში პროდუქტების რაოდენობა).
# __len__() დააბრუნებს პროდუქტების რაოდენობას.
# __eq__() ორი კალათის შედარება – აბრუნებს True, თუ რაოდენობა ტოლია.
# გააკეთე 2 კალათა და შეადარე.
# გააკეთე 3 კალათა და შეადარე.
# გააკეთე 4 კალათა და შეადარე.

# class ShoppingCart:
#     def __init__(self, items):
#         self.items = items

#     def __len__(self):
#         return len(self.items)

#     def __eq__(self, other):
#         return len(self.items) == len(other)
    
# cart1 = ShoppingCart(["apple", "banana", "orange"])
# cart2 = ShoppingCart(["water", "soda", "juice"])
# cart3 = ShoppingCart(["bred", "meat", "milk"])
# cart4 = ShoppingCart(["eggs", "cheese", "butter", "yogurt"])
# print(cart1 == cart2)
# print(cart2 == cart3)
# print(cart3 == cart4)


#3 ამოცანა 3
# გამოიყენე @dataclass მოდული კლასის Book შესაქმნელად:
# ველები: title, author, year.
# დაამატე მეთოდი is_classic() → აბრუნებს True, თუ წელი < 1970.e
# შექმენი რამდენიმე წიგნი და შეამოწმე ფუნქცია.


# @dataclass
# class Book:
#     title: str
#     author: str
#     year: int

#     def is_classic(self):
#         return self.year < 1970

# book1 = Book("Test 1", "Author 1", 1925)
# book2 = Book("Test 2", "Author 2", 1980)

# print(book1.is_classic())
# print(book2.is_classic())

#4 ამოცანა 4
# შექმენი კლასი Person, რომელსაც ექნება __del__() მეთოდი, რომელიც ბეჭდავს "Person removed" როცა ობიექტი წაიშლება.
# შექმენი ობიექტი, შემდეგ წაშალე del-ით და ნახე როგორ რეაგირებს garbage collector.

# class Person:
#     def __init__(self, name):
#         self.name = name
#     def __del__(self):
#         print("Person removed")

# person = Person("John")
# del person

#5 ამოცანა 5
# შექმენი კლასი FunnyCalculator, რომელსაც ექნება:
# __add__() – აბრუნებს "Why are you adding numbers? Just buy a calculator". 
# __mul__() – აბრუნებს "Multiplication is too mainstream...".
# __truediv__() – თუ გაყოფ 0-ზე, ბეჭდავს "ZeroDivisionError? Nah, let’s just say infinity"
# __str__() – "I’m the funniest calculator in Python!".
# ცადე calc + 5, calc * 2, 10 / calc და ნახე რა მოხდება.

# class FunnyCalculator:
#     def __add__(self, other):
#         return "Why are you adding numbers? Just buy a calculator"

#     def __mul__(self, other):
#         return "Multiplication is too mainstream..."

#     def __truediv__(self, other):
#         if other == 0:
#             return "ZeroDivisionError? Nah, let’s just say infinity"
#         else:
#             return "Infinity LOL :D :D :D"

#     def __str__(self):
#         return "I’m the funniest calculator in Python!"

# calc = FunnyCalculator()
# print(calc + 5)
# print(calc * 2)
# print(calc / 5)
