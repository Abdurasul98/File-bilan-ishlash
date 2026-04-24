import os

def read_file(filename:str) -> str |None:
    path = f"data/{filename}.txt"
    if os.path.exists(path=path):
        with open(file=path,mode="r") as file:
            return file.read()
    return None


def append_file(filename:str,data:str) -> bool:
    path = f"data/{filename}.txt"
    with open(file=path,mode="a") as file:
        file.write(data)
        return True