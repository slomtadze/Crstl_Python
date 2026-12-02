from itertools import permutations, cycle, islice, combinations, product
from datetime import datetime, timedelta, date
import random
#1 მოცემულია სიტყვა "ABCD". დაბეჭდე ყველა შესაძლო ვარიანტი და **დაითვალე** რამდენია სულ რაოდენობრივად (უნდა დააბრუნო რიცხვი) 

# word = "ABCD"
# output = list(permutations(word))
# print(output)
# print(len(output))

# 2 იპოვე მომდევნო კვირის პირველი სამშაბათი, საწყისი თარიღი არის დღევანდელი დღე (ხელით არ გაწეროთ თარიღი)

# curr_day = datetime.today().strftime("%w")
# if curr_day == "1":
#     print(f"Next Tuesday is {(datetime.today() + timedelta(days=8)).strftime("%d %b - %a")}")
# else:
#     for i in range(1,8):
#         if (datetime.today() + timedelta(days=i)).strftime("%w") == "2":
#             print(f"Next Tuesday is {(datetime.today() + timedelta(days=i)).strftime("%d %b - %a")}")
#             break


#3 დაადგინე, არის თუ არა შეყვანილი წელი ნაკიანი, მომხმარებელს შემოჰყავს მხოლოდ წელი და ვეუბნებით არის თუ არა ნაკიანი

# input_year = input("შეიყვანეთ წელი: ")
# try:
#     datetime(int(input_year), 2, 29)
#     print("ნაკიანი წელიწადი")
# except ValueError:
#     print("არ არის ნაკიანი წელიწადი")

#4 შექმენი ყველა 3-ელემენტიანი კომბინაცია სიიდან [1,2,3,4,5] (itertools-ის გამოყენებით)

# output = list(islice(cycle([1,2,3,4,5]), 3))
# print(output)



#5 მიიღე ყველა კომბინაცია "XYZ"-ის სიმბოლოებით სიგრძე 1-დან 3-მდე
# მაგალითი: X, Y, Z, XY, XZ, YZ, XYZ უნდა მივიღოთ მსგავსი შედეგი.

# text = "XYZ"
# output_list = []

# for i in range(len(text)):
#     comb = combinations(text, i + 1)
#     for y in comb:
#         if len(list(y)) > 1:
#             output_list.append("".join(list(y)))
#         else:
#             output_list.append(*list(y))
# print(" ".join(output_list))

#6 იღბლიანი დაბადების დღე მოთამაშემ უნდა შეიყვანოს დაბადების თარიღი და თამაში დაითვლის რამდენი დღეა დარჩენილი შემდეგ დაბადების დღემდე
#birthday = date(2000, 12, 10)

# user_birthday = input("შეიყვანეთ დაბადების თარიღი შემდეგი ფორმატით 'YYYY-MM-DD': ")
# user_birthday_as_list = user_birthday.split("-")
# birthday = date(int(user_birthday_as_list[0]), int(user_birthday_as_list[1]), int(user_birthday_as_list[2]))
# curr_day = date.today()
# diff = date(curr_day.year, birthday.month, birthday.day) - curr_day 
# if (curr_day - birthday).days <= 0:
#     print("ჯერ არ დაბადებულხარ :) ")
# elif diff.days < 0:
#     print(f"მომდევნო დაბადების დღემდე დარჩენილია: {365 + diff.days} დღე")
# elif diff.days > 0:
#     print(f"მომდევნო დაბადების დღემდე დარჩენილია: {diff.days} დღე")
# else:
#     print("Happy Birthday")






#7 საცავი - ჯუნიორ ჰაკერი თამაში 
# არის შემდეგი - გვაქვს სეიფი რომელსაც აქვს ციფრები 1-6 მდე პაროლი არ ვიცით, 
# ყოველ დღე კომპიუტერი აგენერირებს ახალ პაროლს (შემთხვევითობის პრინციპით) პაროლი არის 4 ციფრიანი. 
# ჩვენი მიზანია დავწეროთ ისეთი კოდი რომელიც შეამოწმებს ვარიანტებს და როცა მოხდება კომპიუტერის მიერ დაგენერირებული პაროლის დამთხვევა 
# უნდა გამოვიტანოთ შეტყობინება "პაროლი სწორია, საცავი გახსნილია", 
# აუცილებელი პირობაა გამოვიტანოთ ყველა ჩვენს მიერ ნაცადი პაროლი სანამ მივალთ სწორ ვარიანტამდე.

# hidden_password = [random.randint(1,6) for _ in range(4)]
# print("hidden_password: ", hidden_password)
# prod = product([1, 2,3,4,5,6], repeat=4)
# for i in prod:
#     print(list(i))
#     if list(i) == hidden_password:
#         print(f"პაროლი სწორია, საცავი გახსნილია")
#         break



