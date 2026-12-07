import pandas as pd
import openpyxl
from pathlib import Path
import random
#1 წიგნების კატალოგის შექმნა
# Python-ის ლექსიკონი (dict), სადაც შენახული იქნება წიგნების მაღაზიის მინიმუმ 6 წიგნის მონაცემი შემდეგი სვეტებით: title (წიგნის სათაური), genre მაგ. „ფანტასტიკა“, „ისტორიული“, „დეტექტივი“), price (ფასი) და stock (მარაგის რაოდენობა).
# •	გადააქციეთ ლექსიკონი pandas DataFrame-ად და დაბეჭდეთ ტერმინალში.
# •	შეინახეთ ცხრილი ორ ფორმატში: books.xlsx და books.csv (ინდექსების გარეშე, ქართული სიმბოლოების მხარდაჭერით).
# •	წაიკითხეთ შექმნილი books.csv თავიდან და დაბეჭდეთ ცხრილის ზომა (shape) და საშუალო ფასი (price სვეტის mean()).

# library = {
#         "title": ["დათა თუთაშხია", "ვეფხისტყაოსანი", "სამოსელი პირველი", "დიდოსტატის კონსტანტინეს მარჯვენა", "ჯაყოს ხიზნები", "უქარქაშო ხმლები"],    
#         "genre": ["ისტორიული", "პოემა", "ფანტასტიკა", "ისტორიული", "რეალიზმი", "ისტორიული"],
#         "price": [15.5, 20, 14.5, 35, 15, 12],
#         "stock": [5, 8, 15, 4, 5, 9]
#     }

# df_lib = pd.DataFrame(library)
# print(df_lib)
# df_lib.to_excel("books.xlsx", index=False)
# df_lib.to_csv("books.csv", index=False, encoding="utf-8-sig")

# df_lib = pd.read_csv("books.csv")
# print(df_lib.shape)
# print(round(df_lib["price"].mean(), 2))

#2 ახალი სვეტების გამოთვლა და დალაგება
# წაიკითხეთ პირველ ამოცანაში შექმნილი books.xlsx ფაილი. მაღაზიამ გადაწყვიტა ყველა წიგნზე 15%-იანი ფასდაკლების გაკეთება.
# •	დაამატეთ ახალი სვეტი discount_price, სადაც გამოთვლილი იქნება ფასდაკლებული ფასი (price * 0.85), დამრგვალებული 2 ათწილადამდე.
# •	დაამატეთ სვეტი total_value, რომელიც დაითვლის მარაგში არსებული წიგნების სრულ ღირებულებას ფასდაკლებული ფასით.
# •	დაალაგეთ ცხრილი total_value სვეტის მიხედვით კლებადობით (ყველაზე მაღალი ღირებულებიდან) და შეინახეთ ფაილში books_discounted.xlsx.

# df_lib = pd.read_excel("books.xlsx")
# df_lib["discount_price"] = round(df_lib["price"] * 0.85, 2)
# df_lib["total_value"] = round(df_lib["stock"] * df_lib["price"], 2)
# df_lib = df_lib.sort_values("total_value", ascending=False)
# df_lib.to_excel("books_discounted.xlsx", index=False)


#3 ფილტრაცია რამდენიმე პირობით
# წაიკითხეთ მე-2 ამოცანაში შექმნილი books_discounted.xlsx ფაილი და შეასრულეთ ორი ტიპის ფილტრაცია:
# •	იპოვეთ ყველა წიგნი, რომლის ჟანრიც არის „ფანტასტიკა“ და ამავდროულად მისი მარაგი (stock) 10-ზე მეტია. შედეგი შეინახეთ ფაილში fantasy_in_stock.csv.
# •	იპოვეთ ყველა წიგნი, რომლის ფასდაკლებული ფასი (discount_price) 15 ლარზე ნაკლებია ან მისი ჟანრია „დეტექტივი“. შედეგი დაბეჭდეთ ტერმინალში.

# df_disc_lib = pd.read_excel("books_discounted.xlsx")
# df_fantasy_in_stock = df_disc_lib[(df_disc_lib["genre"] == "ფანტასტიკა") & (df_disc_lib["stock"] > 10)]
# df_fantasy_in_stock.to_excel("fantasy_in_stock.xlsx", index=False)
# print(df_disc_lib[(df_disc_lib["price"] < 15) | (df_disc_lib["genre"] == "დეტექტივი")])

#4 ფილიალების ფაილების გაერთიანება და groupby შეჯამება
# წარმოიდგინეთ, რომ კომპანიას აქვს 3 ფილიალი (tbilisi, batumi, kutaisi) და თითოეულის ყოველდღიური გაყიდვები ცალ-ცალკე Excel ფაილში ინახება.
# •	სკრიპტის დასაწყისში შექმენით საქაღალდე branches (Path('branches').mkdir(exist_ok=True)) და მასში ჩაწერეთ 3 ფაილი: tbilisi.xlsx, batumi.xlsx და kutaisi.xlsx. 
# თითოეულში უნდა იყოს სვეტი revenue (შემოსავალი) მინიმუმ 3-4 რიცხვითი მნიშვნელობით.
# •	Path('branches').glob('*.xlsx')-ის გამოყენებით ავტომატურად წაიკითხეთ ყველა ფაილი, 
# თითოეულს დაუმატეთ სვეტი branch (ფილიალის სახელი file.stem-ის მიხედვით) და გააერთიანეთ ერთ DataFrame-ში (pd.concat).

# folder = Path("C:/Users/s.lomtadze/Desktop/Python/Python")
# (folder / "branches").mkdir(exist_ok=True)

# files = {
#     "kutaisi" : [random.randint(100, 2000) for _ in range(4)],
#     "tbilisi" : [random.randint(100, 2000) for _ in range(4)],
#     "batumi" : [random.randint(100, 2000) for _ in range(4)],
# }

# for key, value in files.items():
#     df = pd.DataFrame({"revenue" : value})
#     df.to_excel(folder / "branches" / f"{key}.xlsx", index=False)

# list_glob = Path(folder / "branches").glob("*.xlsx")
# df_s = []
# for file in list_glob:
#     df= pd.read_excel(file)
#     df["branch"] = file.stem
#     df_s.append(df)

# result_summary = pd.concat(df_s)
# print(result_summary)

#5 „ჭუჭყიანი“ მონაცემების გაწმენდა და Excel-ის ფორმულის ჩასმა
# მოცემულია დაუფორმატებელი და ხარვეზიანი მონაცემები. ჯერ შექმენით dirty_orders.csv ქვემოთ მოცემული კოდით, შემდეგ კი გაწმინდეთ იგი და გადაიტანეთ Excel-ში ფორმულებით.
# import pandas as pd

# raw_orders = pd.DataFrame({
#     "customer": [" გიორგი", "მარიამი ", "მარიამი ", "დავითი", None, "თამარი"],
#     "city": ["თბილისი", "რუსთავი", "რუსთავი", None, "გორი", "თბილისი"],
#     "amount": ["250", "140", "140", "არასწორი", "90", "310"]
# })
# raw_orders.to_csv("dirty_orders.csv", index=False, encoding="utf-8-sig")

# •	წაიკითხეთ dirty_orders.csv და მოაშორეთ ზედმეტი სივრცეები customer სვეტში.
# •	წაშალეთ დუბლიკატი ჩანაწერები და ის ხაზები, სადაც customer ცარიელია (.dropna(subset=['customer'])).
# •	ცარიელი city მნიშვნელობები შეავსეთ ტექსტით „მიუთითებელი“ 
# •	გახსენით clean_orders.xlsx openpyxl-ით, ცხრილის ბოლო ხაზის ქვემოთ დაამატეთ ხაზი „სულ ჯამი“ და amount სვეტის ბოლოში ჩაწერეთ რეალური Excel-ის SUM ფორმულა (მაგ. =SUM(C2:C4)).

# raw_orders = pd.DataFrame({
#     "customer": [" გიორგი", "მარიამი ", "მარიამი ", "დავითი", None, "თამარი"],
#     "city": ["თბილისი", "რუსთავი", "რუსთავი", None, "გორი", "თბილისი"],
#     "amount": ["250", "140", "140", "არასწორი", "90", "310"]
# })
# raw_orders.to_csv("dirty_orders.csv", index=False, encoding="utf-8-sig")

# df_raw = pd.read_csv("dirty_orders.csv")

# df_raw["customer"] = df_raw["customer"].str.strip()
# df_raw.drop_duplicates(inplace = True)
# df_raw.dropna(subset=["customer"], inplace=True)
# df_raw.fillna({"city" : "მიუთითებელი"}, inplace=True)
# df_raw["amount"] = pd.to_numeric(
#     df_raw["amount"], errors="coerce"
# ).fillna(0)

# df_raw.to_excel("clean_orders.xlsx", index=False)
# wb_clean = openpyxl.load_workbook("clean_orders.xlsx")
# sheet = wb_clean.active
# sheet["C6"] = "=SUM(C2:C5)"
# wb_clean.save("clean_orders.xlsx")




