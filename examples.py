import json
import random


def make_example():
    name = random.choice(["crown", "cleaning", "hearing aid"])
    percent = random.randint(100, 400)
    extra = random.choice([0, 50, 100, 150, 200])

    if extra == 0:
        sentences = [
            f"{name}: {percent}% of the base price",
            f"For a {name}, we give {percent}% of the base price.",
        ]
    else:
        sentences = [
            f"{name}: {percent}% of the base price + {extra} euros",
            f"For a {name}, we give {percent}% of the base price and {extra} euros more.",
            f"{name}: {extra} euros + {percent}% of the base price",
            f"For a {name}, you get {extra} euros and {percent}% of the base price.",
        ]
    text = random.choice(sentences)
    answer = f"{name}:\n  percent: {percent}\n  extra: {extra}"
    return text, answer


with open("train.jsonl", "w") as file:
    for i in range(1000):
        text, answer = make_example()
        file.write(json.dumps({"text": text, "answer": answer}) + "\n")