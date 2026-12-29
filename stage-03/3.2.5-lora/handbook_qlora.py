# Saved from the old handbook lesson (kept here so nothing is lost).
from peft import LoraConfig, get_peft_model

config = LoraConfig(
    r=8,               # adapter size
    lora_alpha=16,     # adapter effect strength
    lora_dropout=0.05, # helps against overfitting
    target_modules=["q_proj", "v_proj"],  # layer names depend on the model
    task_type="CAUSAL_LM",  # next-token text model
)
model = get_peft_model(base_model, config)
model.print_trainable_parameters()
