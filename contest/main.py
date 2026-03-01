def create_phone_number(lst: list) -> str:
    before = "".join(str(x) for x in lst[0:3])
    mid = "".join(str(x) for x in lst[3:6])
    after = "".join(str(x) for x in lst[6:10])
    return f"({before}) {mid}-{after}"

def duplicate_encode(text: str) -> str:
    textLower = text.lower()
    result = ""
    for ch in textLower:
        if textLower.count(ch) == 1:
            result += "("
        else:
            result += ")"
    return result
    
def is_valid_walk(walk: list) -> bool:
    if len(walk) != 10:
        return False
    a = 0
    b = 0
    for step in walk:
        if step == "n":
            a += 1
        if step == "s":
            a -= 1
        if step == "e":
            b += 1
        if step == "w":
            b -= 1
    return a == 0 and b == 0

def move_zeros(lst: list) -> list:
    not_zero = []
    zero = []
    for x in lst:
        if x == 0:
            zero.append(x)
        else:
            not_zero.append(x)
    result = not_zero + zero
    return result

def find_uniq(lst: list):
    sortLst = sorted(lst)
    if sortLst[0] == sortLst[1]:
        return sortLst[-1]
    else:
        return sortLst[0]