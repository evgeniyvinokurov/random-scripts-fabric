import random

class EightBall2:
    answers = [
	    {"text": "● It is certain.", "val": 1},
	    {"text": "● It is decidedly so.", "val":  1},
	    {"text": "● Without a doubt.", "val":  1},
	    {"text": "● Yes definitely.", "val": 1 },
	    {"text": "● You may rely on it.", "val":  1},        
	    {"text": "● As I see it, yes.", "val":  0.6},
	    {"text": "● Most likely.", "val":  0.8},
	    {"text": "● Outlook good.", "val":  0.7},
	    {"text": "● Yes.", "val":  1},
	    {"text": "● Signs point to yes.", "val":  0.9 },        
	    {"text": "● Reply hazy, try again.", "val":  0.6},
	    {"text": "● Ask again later.", "val":  0.6},
	    {"text": "● Better not tell you now.", "val":  0.4},
	    {"text": "● Cannot predict now.", "val": 0.4 },
	    {"text": "● Concentrate and ask again.", "val": 0.6 },        
	    {"text": "● Don't count on it.", "val":  0.1},
	    {"text": "● My reply is no.", "val":  0},
	    {"text": "● My sources say no.", "val":  0.3},
	    {"text": "● Outlook not so good.", "val": 0.2 },
	    {"text": "● Very doubtful. ", "val": 0.1 }
    ]

    base_value = "8ball"
    
    def __init__(self, salt):
        self.rng = random.Random(f"{self.base_value}:{salt}")

    def get_one(self, ar):
        while True:
            one = self.rng.choice(ar)
            if self.is_ok():
                break
        return one
    
    def get_one_from_int_range(self, min, max):
        min = int(min)
        max = int(max)

        while True:
            int_one = self.rng.randint(min, max)
            if self.is_ok():
                break
        return int_one

    def get_one_free(self, ar):
        return self.rng.choice(ar)

    
    def get_one_from_int_range_free(self, min, max):
        min = int(min)
        max = int(max)

        return self.rng.randint(min, max)
    
    def get_one_free_no_salts(self, ar):
        return random.choice(ar)
    
    def get_one_from_int_range_free_no_salts(self, min, max):
        min = int(min)
        max = int(max)

        return random.randint(min, max)
    
    def is_ok(self):
        ball_answer = self.rng.choice(self.answers)
        return self.rng.random() < ball_answer["val"]


# --- Пример использования ---
if __name__ == "__main__":
    e82 = EightBall2("test test generate yes yes")

    for i in range(1, 11):
        is_success = e82.is_ok()
        print(f"Попытка {i}: {'Да (верно)' if is_success else 'Нет'}")