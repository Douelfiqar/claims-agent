import json
from prompt import make_prompt
from datasets import Dataset
from peft import LoraConfig
from trl import SFTConfig, SFTTrainer


examples = []

with open("train.jsonl") as file:
    for line in file:
        example = json.loads(line)
        examples.append({
            "prompt": [{"role": "user", "content": make_prompt(example["text"])}],
            "completion": [{"role": "assistant", "content": example["answer"]}]
        })

settings = SFTConfig(
    output_dir="student",
    num_train_epochs=1,
    learning_rate=2e-4,
    model_init_kwargs={"dtype": "bfloat16", "use_kernels": False},
)

trainer = SFTTrainer(
    model="Qwen/Qwen3-1.7B",
    args=settings,
    train_dataset=Dataset.from_list(examples),
    peft_config=LoraConfig(task_type="CAUSAL_LM"),
)

trainer.train()
trainer.save_model()