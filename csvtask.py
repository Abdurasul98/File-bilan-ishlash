import csv


index = 0
user = []
while index < 3:
    name = input("name: ")
    age = int(input("age: "))
    gender = input("gender: ")
    users = [name,age,gender]
    user.append(users)
    index += 1
else:
    user.insert(0,['name','age','gender'])

with open(file="test.csv", mode="w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(user)



