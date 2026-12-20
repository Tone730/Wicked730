"""Wicked730 SFT with Unsloth (QLoRA). Run on CUDA GPU: pip install unsloth trl datasets"""
from unsloth import FastLanguageModel
from datasets import load_dataset
from trl import SFTTrainer, SFTConfig
BASE="huihui-ai/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated"  # fallback: huihui Qwen3.8-27B abliterated HF repo
model,tok=FastLanguageModel.from_pretrained(BASE,max_seq_length=8192,load_in_4bit=True)
model=FastLanguageModel.get_peft_model(model,r=32,lora_alpha=32,lora_dropout=0.0,target_modules=["q_proj","k_proj","v_proj","o_proj","gate_proj","up_proj","down_proj"])
ds=load_dataset("json",data_files="../../data/train.jsonl",split="train")  # messages format, see data/README.md
def fmt(ex): return {"text":tok.apply_chat_template(ex["messages"],tokenize=False)}
ds=ds.map(fmt)
trainer=SFTTrainer(model=model,tokenizer=tok,train_dataset=ds,args=SFTConfig(output_dir="out-wicked730",per_device_train_batch_size=2,gradient_accumulation_steps=8,num_train_epochs=3,learning_rate=1e-4,lr_scheduler_type="cosine",warmup_ratio=0.03,logging_steps=10,save_strategy="epoch",bf16=True,report_to=[]))
trainer.train()
model.save_pretrained_merged("wicked730-merged",tok,save_method="merged_16bit")
model.save_pretrained_gguf("wicked730-gguf",tok,quantization_method="q4_k_m")
