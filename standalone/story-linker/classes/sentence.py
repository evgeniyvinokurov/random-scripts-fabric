import random
import json

class Sentence:
    patterns = []
    obj = {}
    text = ""

    def __init__(self, data):
        self.patterns = []
        self.get(data)

    @staticmethod
    def choice(ar):
        return random.choice(ar)

    @staticmethod
    def getData():
        with open("./data.json", mode="r", encoding="utf-8") as f:
            return json.loads(f.read())
        
    @staticmethod
    def getName():
        with open("./data.json", mode="r", encoding="utf-8") as f:
            data = json.loads(f.read())["data"]
            first = Sentence.choice(data["1st"]["begin"]) + Sentence.choice(data["1st"]["end"])
            return first

    def getDoes(self, doesp, data):
        self.patterns.append(doesp["pattern"])
        sentfrag = doesp["pattern"].split("-")
        text = ""

        for i in sentfrag:
            if i == "this":
                does = Sentence.choice(doesp["data"])
                text = text + " " + does
                self.obj["this"] = does
            elif i == "1st":
                first = Sentence.choice(data["1st"]["begin"]) + Sentence.choice(data["1st"]["end"])
                text = text + " " + first
                self.obj["1st"] = first
            elif i == "pre":
                pre = Sentence.choice(data["pre"])
                text = text + " " + Sentence.choice(data["pre"])
                self.obj["pre"] = pre                
        
        return text.strip()
        

    def get(self, data):
        p = Sentence.choice(data["sentence-patterns"])
        self.patterns.append(p)
        sent = p.split("-")
        
        self.text = ""

        for i in sent:
            if i == "when":
                when = Sentence.choice(data["when"])
                self.text = self.text + " " + when
                self.obj["when"] = when
            elif i == "like":
                like = Sentence.choice(data["like"])                
                self.text = self.text + " " + like
                self.obj["like"] = like
            elif i == "does":
                doesp = Sentence.choice(data["does"])
                does = self.getDoes(doesp, data)
                self.text = self.text + " " + does
                self.obj["does"] = does
        
        self.text = self.text.strip() + "."

