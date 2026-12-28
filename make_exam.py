import json
import random


def make_example():
    name = random.choice(["crown", "cleaning", "hearing aid"])
    percent = random.randint(100, 400)
    extra = random.choice([0, 50, 100, 150, 200])

    if extra == 0:
        sentences = [
            f"We pay {percent}% of the base price for a {name}.",
        ]
    else:
        sentences = [
            f"We pay {extra} euros plus {percent}% of the base price for a {name}.",
        ]
    text = random.choice(sentences)
    answer = f"{name}:\n  percent: {percent}\n  extra: {extra}"
    return text, answer


with open("exam.jsonl", "w") as file:
    for i in range(100):
        text, answer = make_example()
        file.write(json.dumps({"text": text, "answer": answer}) + "\n")