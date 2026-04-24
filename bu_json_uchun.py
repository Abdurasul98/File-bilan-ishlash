import json
# while True:
#     choese = input("tanlov: ")
#     if choese == "yes":
#         ism = input(">>> ")
#         yosh = int(input(">>> "))
#         fanlar = input(">>> ").split(",")
#     else:
#         break
# talaba = [
#     {
#         "Ism": ism,
#         "Yosh":yosh,
#         "Fanlar":list(fanlar)
#     }
# ]


# file_name = "talabalar.json"
# with open(file_name , "a" ,encoding="utf-8") as file:
#     json.dump(talaba,file,indent=4)

import json

# def mahsulot_yoz(mahsulot_dict, fayl_nomi):
#     with open(fayl_nomi,"w",encoding= "utf-8") as fayl:
#         json.dump(mahsulot_dict,fayl,indent=4)


# def mahsulot_oqish(fayl_nomi):
#     with open(fayl_nomi,"r") as fayl:
#         natija = json.load(fayl)
#         summa = natija["narxi"] * natija["miqdori"]
#         return summa



# fayl_nomi = "natija.json"
# nomi = input("Nomi: ")
# narxi = int(input("narxi: "))
# miqdori = int(input("miqdori: "))

# mahsulot_dict = {
#     "nomi": nomi,
#     "narxi": narxi,
#     "miqdori": miqdori
# }

# mahsulot_yoz(mahsulot_dict,fayl_nomi)
# natija = mahsulot_oqish(fayl_nomi)
# print(natija)


import json

def talabalar_yoz(royxat, fayl_nomi):
    with open(fayl_nomi,"w", encoding="utf-8") as file:
        json.dump(royxat,file,indent=4)


def talabalar_oqish(fayl_nomi):
    with open(fayl_nomi, "r", encoding="utf-8") as file:
        natija = json.load(file)
        for i in natija:
            print(len(i["Fanlar"]))



fayl_nomi = "talabalar_natija.json"
talabalar = []

while True:
    choese = input("Tanlov: ")
    if choese == "yes":
        ism = input("Ism: ")
        yosh = int(input("Yosh: "))
        fanlar = input("Fanlar: ").split(',')

        talaba_royxat = {
                "Ism":ism,
                "Yosh":yosh,
                "Fanlar":fanlar
            }
    
        talabalar.append(talaba_royxat)
    else:
        break

talabalar_yoz(talabalar,fayl_nomi)
talabalar_oqish(fayl_nomi)
