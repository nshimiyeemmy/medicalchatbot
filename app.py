import gradio as gr
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
from peft import LoraConfig, get_peft_model, PeftModel
model_name = 'TinyLlama/TinyLlama-1.1B-Chat-v1.0'
tokenizer = AutoTokenizer.from_pretrained(model_name)
base_model = AutoModelForCausalLM.from_pretrained(model_name)
lora_config = LoraConfig(
    r=8,
    lora_alpha=16,
    target_modules=["q_proj", "v_proj"],
    lora_dropout=0.05,
    bias="none",
    task_type="CAUSAL_LM"
)
model = get_peft_model(base_model, lora_config)

def medical_chatbot(query):
    prompt = f"Instruction: {query}\nResponse:"
    input_ids = tokenizer(prompt, return_tensors='pt').input_ids.to(model.device)
    with torch.no_grad():
        output = model.generate(input_ids, max_new_tokens=128)
    decoded = tokenizer.decode(output[0], skip_special_tokens=True)
    response = decoded.split('Response:')[-1].strip()
    return response

demo = gr.Interface(
    fn=medical_chatbot,
    inputs=gr.Textbox(lines=2, placeholder="Ask a medical question..."),
    outputs="text",
    title="Medical Assistant Chatbot",
    description="Ask medical questions and get answers from a fine-tuned LLM."
)

demo.launch(share=True)
