import random
import logging

#1 შექმენი გენერატორი, რომელიც ტექსტის თითოეულ სიმბოლოს აბრუნებს.

# word = "CODE"
# chars = (char for char in word)
    
# for char in chars:
#     print(char)

# 2 დაწერე პროგრამა რომელშიც მომხმარებელი შემოიყვანს მხოლოდ ციფრებს, ლოგიკა
# უნდა იყოს შემდეგი: გვაქვს კონკრეტული ლისტი და მომხმარებელი უნდა მიწვდეს
# შემოყვანილი ციფრით რომელიმე ელემენტს, თუ ვერ მიწვდება პროგრამა შეცდომაზე არ
# უნდა გავიდეს.

# arr = [1,2,3,4,5,6,7,8,9]
# user_num = input("შემოიყვანეთ ციფრი: ")
# try:
#     if int(user_num) in arr:
#         print("Exists")
# except ValueError:
#     print("Numbers Only")
# else:
#     print("Does not exists")

#3 შექმენი დეკორატორი, რომელიც ითვლის რამდენჯერ გამოიძახეს ფუნქცია.
# მაგალითი: 
# @counter
# def say():
# print("Hi")
# say()
# say()
# გამოძახება: 1
# Hi
# გამოძახება: 2
# Hi

# count = 1
# def counter(func):
#     def wrapper():  
#         global count      
#         print(f"Call {count}")
#         result = func()
#         count += 1
#         return result
#     return wrapper

# @counter
# def say():
#     print("hi")

# say()
# say()

#4 შექმენი პროგრამა სადაც მომხმარებელი ეჯიბრება კომპიუტერს: ქვა/ბადე/მაკრატელის თამაშში, თამაში არის სამამდე, კომპიუტერი შემთხვევითობის
# პრინციპით ირჩევს ამ სამიდან 1-ს , ასევე ტერმინალში მომხმარებელი წერს ერთ-ერთს, 
# ერთნაირის შემთხვევაში ფრეა და გრძელდება თამაში 3-მდე, ვინც პირველი
# მიაღწევს 3-ს გამოიტანე შეტყობინება .....-მ გაიმარჯვა, ყველა ნათამაშები ხელი
# უნდა შეინახოო ლოგირების ფაილში.


# logging.basicConfig(level=logging.INFO)

# action_list = ["rock", "scissors", "paper"]
# user_count = 0
# bot_count = 0
# while True:    
#     user_ans = input("Enter your choise (rock / scissors / paper): ")
#     bot_choice = random.choice(action_list)
#     match user_ans:
#         case "rock":
#             if bot_choice == "scissors":
#                 user_count += 1
#             elif bot_choice == "paper":
#                 bot_count += 1
#         case "scissors":
#             if bot_choice == "paper":
#                 user_count += 1
#             elif bot_choice == "rock":
#                 bot_count += 1
#         case "paper":
#             if bot_choice == "rock":
#                 user_count += 1
#             elif bot_choice == "scissors":
#                 bot_count += 1
#     logging.info(f"User {user_count} : {bot_count} Bot")
#     if user_count == 3 or bot_count == 3:
#         print("User is WINNER" if user_count == 3 else "User LOST")
#         break
    





#5 პროგრამა კამათელზე - გვყავს ორი მომხმარებელი Gamer 1 & Gamer 2,
# თითოეულს უნდა გავაგორებინოთ კამათელი თითო თითოჯერ, თუ ფრეა ვიმეორებთ,
# სხვა შემთხვევაში მოგებულ მოთამაშეს უნდა ვკითხოთ კიდევ 1 შანსს მისცემს თუ
# არა წაგებულს და კიდევ გააგორებს თუ არა, თუ უარია ვამთავრებთ, თუ თანახმაა
# იგივე ლოგიკა უნდა გაგრძელდეს სანამ უარს არ იტყვის ერთ-ერთი.

# while True:
#     gamer_1 = random.randint(1,6)
#     gamer_2 = random.randint(1,6)
#     print(f"'Gamer 1' {gamer_1} : {gamer_2} 'Gamer 2'")    
#     if gamer_1 == gamer_2:
#             print("IT's a Draw. Again!")
#             continue    
#     winner = "Gamer 1" if gamer_1 > gamer_2 else "Gamer 2"
#     print(f"{winner} Wins!")
#     while True:
#         new_game = input(F"{winner} Next game? (y/n): ")
#         if new_game == "y" or new_game == "n":
#             break
#         else:
#             print("Only 'y' or 'n'") 
#     if new_game == "n":
#         break
    
    




