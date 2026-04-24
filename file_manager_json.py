import  json
import os


def write_to_json(file:str,data:list):
    path = f"data/{file}.json"
    with open(file=path, mode="w") as file:
        json.dump(data,file,indent=4)

def read_from_json(file:str):
    path = f"data/{file}.json"
    if os.path.exists(path=path) and os.path.getsize(path) >0:
        with open(file=path,mode="r") as file:
            return json.load(file)
    return list()