from peft import PeftModel;
from transformers import AutoModelForCausalLM, AutoTokenizer;
import json;
import yaml;
from prompt import make_prompt


name = "Qwen/Qwen3-1.7B"
tokenizer = AutoTokenizer.from_pretrained(name)
model = AutoModelForCausalLM.from_pretrained(name, dtype="bfloat16", device_map="cuda", use_kernels=False)
model = PeftModel.from_pretrained(model, "student")


with open("exam.jsonl") as file:
    questions = [json.loads(line) for line in file]

def same(ai_answer, correct_answer):
    try:
        return yaml.safe_load(ai_answer) == yaml.safe_load(correct_answer)
    except yaml.YAMLError:
        return False

def ask(text):
    messages = [{"role": "user", "content": make_prompt(text)}]
    question = tokenizer.apply_chat_template(
        messages,
        add_generation_prompt=True,
        enable_thinking=False,
        return_tensors="pt",
    ).to("cuda")

    output = model.generate(**question, max_new_tokens=100, do_sample=False)

    start = question["input_ids"].shape[1]
    return tokenizer.decode(output[0][start:], skip_special_tokens=True)


good = 0

for example in questions:
    ai_answer = ask(example["text"])
    if same(ai_answer, example["answer"]):
        good = good + 1
    else:
        print("correct answer:", example["answer"])
        print("ai answer", ai_answer)
        print("---------------------------------------")


print(good, "/", len(questions))