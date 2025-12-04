from pathlib import Path
def solution(data:Path = "3A/data.txt"):
    with open(data,"r",encoding="utf-8") as file:
        data = file.read().split(sep=",")
    ids = []
    for sample in data:
        for id in sample.split("-"):
            if check_duplicate(id):
                ids.append(id)
    res = sum([int(x) for x in ids])
    print(res)
    
def check_duplicate(sample:str) -> bool:
    
    