import random, string, datetime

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
#     password_as_list = list(password)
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

# fibonacci = [0,1]
# fibonacci_length = 0
# while fibonacci_length == 0:
#     user_input = input("Enter Fibonacci Length: ")
#     if user_input.isalpha():
#         print("შენ შემოიტანე ასობგერა. არასწორია, მხოლოდ რიცხვი!")
#     elif not (user_input.isalpha() or user_input.isdigit()):
#         print("შენ შემოიტანე სიმბოლო არასწორია, მხოლოდ რიცხვი!")
#     elif user_input.isdigit():
#         if int(user_input) < 3:
#             print("რიცხვი უნდა იყოს მინიმუ 3")
#         else:
#             fibonacci_length = int(user_input)
#             break
#     else:
#         print("შემოიტანე მხოლოდ რიცხვი!")

# while len(fibonacci) < fibonacci_length:
#     fibonacci.append((fibonacci[-1] + fibonacci[-2]))

# print(f"Fibonacci Number: {fibonacci}")

 #4 პალინდრომი ამოცანა: შეამოწმე, არის თუ არა შეყვანილი ტექსტი პალინდრომი (მხოლოდ ასოები/ციფრები). 
 # თუ არაა, შესთავაზე ყველაზე ახლო პალინდრომი ერთი სიმბოლოს ჩასმით/წაშლით.

# def check_polindrom(word_to_check):
#     as_list = list(word_to_check)
#     rev = list(reversed(as_list)) 
#     change_count = 0
#     for index, char  in enumerate(as_list):
#         if index < len(as_list) / 2:
#             if as_list[index] == rev[index]:
#                 continue
#             else: 
#                 as_list[index] = rev[index]
#                 change_count += 1
#     if change_count == 0:
#         return "The Word is Polindrom"
#     elif change_count == 1:
#         return f"Word isn't polindrom, Nearest polidnrom is {"".join(as_list)}"
#     else:
#         return f"Word isn't polindrom, No Polindrom with 1 change only"

# output = check_polindrom("laopl")
# print(output)





#5 ზედმეტსახელების გენერატორი
# მომხმარებელს შემოაქვს მხოლოდ ერთი სიტყვა(სხვა შემთხვევები დაბლოკე) და შენ სთავაზობ 5
# ზედმეტსახელს ამ სიტყვასთან კავშირში.


# while True:
#     nicknames_list = []
#     user_word = input("შეიყვანეთ მხოლოდ 1 სიტყვა: ")
#     if not user_word.isalpha():
#         print("შეიყვანეთ მხოლოდ სიტყვა!!!")
#     else:
#         nicknames_list.append(user_word + "_" + user_word)
#         nicknames_list.append("_".join([user_word,str(datetime.datetime.now().year)]))
#         as_list = list(user_word)
#         nicknames_list.append("_".join([user_word,"".join(list(reversed(as_list)))]))
#         nicknames_list.append("_".join([user_word,user_word[:2]]))
#         nicknames_list.append("_".join([user_word,user_word[-2:]]))
        
#     for index, nickname in enumerate(nicknames_list):
#         print(f"nickname version {index + 1}: {nickname}")
#     break



#6 სორტირება
# მომხმარებელს შემოჰყავს რიცხვები თითო გამოტოვებით, (ულიმიტოდ რამდენიც უნდა) პროგრამა
# სთავაზობს როგორ უნდა რომ დაუსორტირდეს აღნიშნული: კლებადობით, ზრდადობით, random-ად,
# მხოლოდ უნიკალური მონაცემები დატოვოს. რომელსაც აირჩევს უნდა გამოვიდეს ზუსტად ისე
# დალაგებული სია.

# while True:
#     number_input = input("რიცხვები თითო გამოტოვებით: ")
#     as_list = number_input.rstrip().split(" ")
#     if len(as_list) == 1:
#         print("შეიყვანეთ თითო გამოტოვებით")
#         continue
#     elif any(not num.isdigit() for num in as_list):
#         print("შეიყვანეთ მხოლოდ რიცხვები გამოტოვებით")
#         continue
#     for index, num in enumerate(as_list): 
#         as_list[index] = int(num)    
#     while True:
#         sort_choise = input("შეიყვანეთ სასურველი რიგითობის შესაბამისი ციფრი: \n1. კლებადობით \n2. ზრდადობით \n3. Random \n4. მხოლოდ უნიკალურები\n")
#         if not sort_choise.isdigit():
#             print("შეიყვანეთ მხოლდო ციფრი")
#             continue
#         elif int(sort_choise) not in range(1,5):
#             print("შეიყვანეთ მხოლდო 1-დან 4-მდე")
#             continue
#         else:
#             match int(sort_choise):
#                 case 1:
#                     as_list.sort(reverse = True)
#                 case 2:
#                     as_list.sort()
#                 case 3:
#                     random.shuffle(as_list)
#                 case 4:
#                     as_list = set(as_list)
#         print(" ".join(list(map(str, (as_list)))))
#         break
#     break
    



#7 ტექსტის ფილტრი
# მომხმარებელი შეჰყავს ტექსტი.
# ამოცანა: პროგრამამ უნდა წაშალოს ყველა ციფრი და სიმბოლო, დატოვოს მხოლოდ ასოები და
# სივრცეები.

# while True:
#     user_text = input("შეიყვანეთ ტექსტი ან მიუთითეთ 'exit': ")
#     if user_text == "exit":
#         break
#     output_list = []
#     for char in user_text:
#         if char.isdigit() or char == " ":        
#             output_list.append(char)
            
#     user_text = ("".join(output_list))
#     print(user_text)

#8 პირამიდა
# მომხმარებელი შეჰყავს რიცხვების სია (მაგ. 3,5,7,2).
# ამოცანა: შექმენი “პირამიდა”, სადაც ყოველი ახალი რიგი ზემოთაა წინა ორი რიცხვის ჯამი.
# 3 5 7 2 1 2
# 8 12 9 3 3
# 20 21 12 6
# 41 33 18
# 74 51
# 125

# while True:
#     user_input = input("შეიყვანეთ მიმდევრობა (მაგ: 5,6,7 ...) ან მიუთითეთ 'exit': ")
#     if user_input == "exit":
#         break
#     as_list = user_input.split(",")
#     if len(as_list) == 1:
#         print("შეიყვანეთ შესაბამისი ფორმატით!")
#         continue
#     if any((not num.isdigit() for num in as_list)):
#         print("შეიყვანეთ მხოლოდ ციფრები")
#         continue 
#     pyramid = [list(int(num) for num in as_list)]
    
#     while len(as_list) > 1:
#         row = []
#         for i in range(len(as_list) - 1):
#             row.append(int(as_list[i]) + int(as_list[i + 1]))
#         pyramid.append(row)
#         as_list = row
#     [print(lst) for lst in pyramid]
#     break 


#9 მომხმარებელი შეჰყავს ნებისმიერი ტექსტი, მოძებნე, რომელი სიტყვა მეორდება ტექსტში ყველაზე
# მეტჯერ. მაგ: "Python is great and python is easy" → ყველაზე ხშირია
# "python". თუ ორი ან მეტი სიტყვაა ტოლი, დააბრუნე ყველა.

# while True:
#     sentence = input("შიეყვანეთ წინადადება:")
#     sentence_as_list = sentence.lower().split(" ")
#     if len(sentence_as_list) == 1:
#         print("შეიყვანეთ 1-ზე მეტი სიტყვა")
#         continue
#     counts = {}
#     for word in sentence_as_list:
#         if word in counts:
#             counts[word] += 1
#         else:
#             counts[word] = 1
#     max_count = max(counts.values())
#     max_count_words = []
#     for word, count in counts.items():
#         if count == max_count:
#             max_count_words.append(word) 
#     print(f"ყველაზე ხშირი სიტყვებია: {", ".join(max_count_words)}")
#     break


#10 მომხმარებელს შეჰყავს წინადადება, ამოცანა: გამოიანგარიშე თითოეული სიტყვის სიგრძე და
# დააბრუნე dictionary
# მაგალითად: "Python is fun" → {"Python": 6, "is": 2, "fun": 3}

# while True:
#     sentence = input("შიეყვანეთ წინადადება:")
#     sentence_as_list = sentence.split(" ")
#     output_dict = {}
#     for word in sentence_as_list:
#         output_dict[word] = len(word)
#     print(output_dict)
#     break









