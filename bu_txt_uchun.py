import os

# """Python oson til.
# Fayllar bilan ishlash qiziqarli.
# Dasturlashni sevaman.
# """

# with open(file = "matn.txt", mode = "w", encoding="utf-8") as file:
#     file.write("""Python oson til.
# Fayllar bilan ishlash qiziqarli.
# Dasturlashni sevaman.
# """)
    
# with open(file = "matn.txt", mode = "r", encoding="utf-8") as file:
#     natija = file.read()
#     print(natija)



"""Kitob o'qish
Dastur tuzish
Uy ishlarini bajarish
Sport bilan shug'ullanish
Do'stlar bilan uchrashish
"""


with open("topshiriqlar.txt", "w") as file:
    file.write("""Kitob o'qish
Dastur tuzish
Uy ishlarini bajarish
Sport bilan shug'ullanish
Do'stlar bilan uchrashish
""")
with open("topshiriqlar.txt", "a") as file:
    file.write("Onamga yordam berish")

with open("topshiriqlar.txt","r") as file:
    for index , matn in enumerate(file,1):
        print(index,matn.strip())