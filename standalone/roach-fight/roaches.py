import random
import argparse
import petname

def getroach():
    roach = params()
    roach["num"] = random.randint(1,99)
    roach["name"] = getname()
    return roach

def params():
    params = dict()
    params["weight"] = random.randint(70,100)
    params["fast"] = random.randint(700,900)
    params["luck"] = random.randint(0,99999)
    return params

def getname():
    parser = argparse.ArgumentParser(description="Generate human readable random names")
    parser.add_argument("-w", "--words", help="Number of words in name, default=2", default=2)
    parser.add_argument("-s", "--separator", help="Separator between words, default='-'", default="-")
    parser.options = parser.parse_args()
    return petname.Generate(int(parser.options.words), parser.options.separator)
