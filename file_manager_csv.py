import csv
import os.path


def writerows(filename:str,data:list):
    path = f"data/{filename}.csv"
    with open(file=path, mode="w",encoding="utf-8",newline="") as file:
        writer = csv.writer(file)
        writer.writerow(data)

def reader(filename:str):
    path = f"data/{filename}.csv"
    if os.path.exists(path=path):
        with open(file=path, mode="r",encoding="utf-8",newline="") as file:
            reader = csv.reader(file)
            return list(reader)
    return list()


def append(filename:str,data:list):
    path = f"data/{filename}.csv"
    with open(file=path, mode="a",encoding="utf-8",newline="") as file:
        writer = csv.writer(file)
        writer.writerow(data)