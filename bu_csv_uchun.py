import csv
import os
# fayl_name = "mahsulotlar.csv"
# with open(fayl_name, "w", encoding="utf-8",newline="") as file:
#     writer = csv.writer(file)
#     writer.writerow(["Mahsulot","Narx","Miqdor"])
#     while True:
#         choese = input("Tanlov: ").lower()
#         if choese == "yes":
#             mahsulot = input("Mahsulot: ")
#             narx = int(input("Narx: "))
#             miqdor = int(input("Miqdor: "))
#             writer.writerow([mahsulot,narx,miqdor])
#         else:
#             break
    
# with open(fayl_name, "r" , encoding="utf-8") as file:
#     reader = csv.reader(file)
#     for row in reader:
#         print(row)


# fayl_name = "buyurtmalar.csv"
# with open(fayl_name, "w" , encoding="utf-8",newline="") as file:
#     writer = csv.writer(file)
#     writer.writerow(["Mahsulot", "Narx", "Miqdor", "Umumiy"])
#     while True:
#         choese = input("Kiritasmi yana yes/no: ").lower()
#         if choese == "yes":
#             mahsulot = input("Mahsulot: ")
#             narx = int(input("Narx: "))
#             miqdor = int(input("Miqdor: "))
#             umumiy = narx * miqdor
#             writer.writerow([f"Mahsulot:{mahsulot}",f"Narxi: {narx} so'm",f"Miqdori: {miqdor} ta",f"Umumiy: {umumiy} so'm"])
#         elif choese == "no":
#             break

# with open(fayl_name, "r" , encoding="utf-8") as file:
#     reader = csv.reader(file)
#     for index ,row in enumerate(reader,1):
#         print(index,row)

import csv
import os

filename = input("File name: ")

path = f"./data/{filename}.csv"
with open(path, "w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    header = ["name", "age"]
    writer.writerow(header)

    name = input("name: ")
    age = int(input("age: "))
    writer.writerow([name, age])


