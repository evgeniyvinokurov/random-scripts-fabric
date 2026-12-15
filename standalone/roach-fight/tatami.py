import random

def fight(fighters):
    while len(fighters) > 1:
        fighter1 = random.choice(fighters)
        fighter2 = fighter1
        while (fighter1["num"] == fighter2["num"]):
            fighter2 = random.choice(fighters)
        result = battle(fighter1, fighter2)
        fighters.remove(result["loser"])
        i = 0
        for f in fighters:
            if fighters[i]["num"] == result["winner"]["num"]:
                fighters[i]["luck"] += winnerluck()
            i += 1
    return fighters[0]

def battle(f1, f2):
    result = dict()
    formula1 = formula(f1)
    formula2 = formula(f2)
    if formula1 > formula2:
        result["loser"] = f2
        result["winner"] = f1
    else:
        result["loser"] = f1
        result["winner"] = f2
    return result

def formula(f):
    return f["weight"]*f["fast"] + f["luck"] + weather()

def weather():
    return random.randint(0, 50000)

def winnerluck():
    return random.randint(0, 5000)
