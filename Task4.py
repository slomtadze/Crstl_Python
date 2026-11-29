import random, string

# #1 დაწერეთ პაროლის გენერატორი.
# დავალების შესრულებაში დაგეხმარებათ: random მოდული, while ან for ციკლი, list, სტრიქონის ფორმატირება.
# input ის მეშვეობით უნდა შეგვეძლოს მითითება რა სიგრძის პაროლი გვინდა და რა სიმბოლეობიდან გენერირდება იგი: 
# პაროლის სიგრძეს ირჩევს მომხმარებელი, უნდა თუ არა სიმბოლოები, რიცხვები, დიდი/პატარა ასოები (ლათინურად) 
# თუ ქართულს შემოიტანს უნდა დაუწერო რომ “შეიყვანე მხოლოდ ლათინური ასოები”

# symbols = ["#","$","&","@",]
# password = []
# while len(password) == 0:
#     length = 0
#     letters = []
#     symbols_digits = 0    
#     while True:
#         pass_len = input("მიუთითეთ პაროლის სიგრძე (მხოლოდ ციფრები): ")
#         if pass_len.isdigit():
#             if int(pass_len) < 4 or int(pass_len) > 20:
#                 print("სიგრძე უნდა იყოს 4-დან 20-ს ჩათვლით")
#             else:
#                 length = int(pass_len)
#                 break    
#         else:
#             print("ეიყვანეთ მხოლოდ ციფრები")      
#     while True:
#         symbol = input("გსურთ სიმბოლოები და რიცხვები? 'კი' ან 'არა': ")
#         if symbol == "კი" or symbol == "არა":
#             symbols_digits = 1 if symbol == "კი" else 0
#             break
#         else:
#             print("შეიყვანეთ მხოლოდ 'კი' ან 'არა'")
#     while True:
#         letter = input("მიუთითე სასურველი ასოები ლათინურად (გადაბმულად)?: ")
#         if len(letter) > 0 and letter.strip().isalpha():
#             if letter.strip().isascii():
#                 letters = letter
#                 break
#             else:
#                 print("შეიყვანეთ მხოლოდ ლათინური ასოები")
#         else:
#             print("მიუთითეთ მხოლოდ ასოები")  
#     for i in range(length):
#         rand_choise = random.choice([0,1,2]) if symbols_digits == 1 else 0
#         if rand_choise == 0:
#             password.append(random.choice(letters))
#         else: 
#             password.append(str(random.randint(0,9)) if rand_choise == 1 else random.choice(symbols))
#     password_output ="".join(password) 
#     print(f"თქვენი პაროლია: {password_output}")


#2 პაროლის შეფასება ამოცანა: მომხმარებლის შეყვანილი პაროლი შეაფასე 0–10 შკალით: სიგრძე, ციფრები, სიმბოლოები,
# დიდი/პატარა ასოები, განმეორებადი სიმბოლოების არსებობა.
# მოთხოვნები: გამოიტანე “weak/medium/strong”.

# def password_check(password):
#     score = 0
#     password_as_list = password.split()
#     length = len(password_as_list)    
#     if length >= 12:
#         score += 2
#     if any(char.isdigit() for char in password):
#         score += 2
#     if any(char.isupper() for char in password):
#         score += 2
#     if len(set(password_as_list)) == length:
#         score += 2        
#     for char in password_as_list:
#         if (char.isalpha() and char.isascii()) or char.isdigit():
#             continue
#         else:
#             score += 2
#             break
#     result = ""
#     if score >= 8:
#         result = "Strong"
#     else:
#         result = "Medimum" if score > 4 else "Weak"
    
#     return result

# exaple = password_check("saasssddsd")
# print(f"თქვენი პაროლის სიძლიერე არის: {exaple}")

 
#3 დაწერე ფუნქცია (ფიბონაჩის რიგი) - *რა არის ფიბონაჩი - ბოლო ორი ელემენტის ჯამით ვამატებთ ახალ რიცხვს*, 
# სანამ სიგრძე არ გახდება მომხმარებლის მიერ შემოყვანილი რიცხვი, აუცილებლად უნდა შემოიტანოს რიცხვი, სხვა რამის შემოტანის დროს უნდა შემოწმდეს რა შემოიტანა მომხმარებელმა 
# და უნდა დაუსახელო აღნიშნული და უთხრა რომ მხოლოდ რიცხვი შემოიტანოს. მაგ: შემოიტანა სიმბოლო, უნდა უთხრა შენ შემოიტანე სიმბოლო არასწორია, მხოლოდ რიცხვი!

fibonacci = [0,1]
fibonacci_length = 0
while True:
    if fibonacci_length != 0:
        break
    user_input = input("Enter Fibonacci Length: ")
    if user_input.isalpha():
        print("შენ შემოიტანე ასობგერა. არასწორია, მხოლოდ რიცხვი!")
    elif not (user_input.isalpha() or user_input.isdigit()):
        print("შენ შემოიტანე სიმბოლო არასწორია, მხოლოდ რიცხვი!")
    elif user_input.isdigit():
        if int(user_input) < 3:
            print("რიცხვი უნდა იყოს მინიმუ 3")
        else:
            fibonacci_length = int(user_input)
            break
    else:
        print("შემოიტანე მხოლოდ რიცხვი!")

print("len: ", len(fibonacci))
print("use: ", fibonacci_length)

while len(fibonacci) < fibonacci_length:
    print("second loop")
    fibonacci.append((fibonacci[-1] + fibonacci[-2]))

print(f"Fibonacci Number: {fibonacci}")

 




