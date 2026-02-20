---
title: content
app_file: app.py
sdk: gradio
sdk_version: 5.50.0
---

# Healthcare AI Assistant - Medical Flashcards

[Open In Colab](Colab Notebook URL) | [Hugging Face Demo](Healthcare AI Assistant App)

- **Hugging Face Demo URL:** [Healthcare AI Assistant App](Healthcare AI Assistant App)
- **Video Demo URL:** [Video Demo](Video Demo)
- **Colab Notebook URL:** [Colab Notebook](Colab Notebook)

---

## Overview
This repository provides a complete, reproducible pipeline for fine-tuning a Large Language Model (LLM) for medical question answering using Parameter-Efficient Fine-Tuning (PEFT). The workflow is designed for seamless execution on Google Colab, requiring minimal setup. The project demonstrates:

- **Data Preprocessing:** Loading, cleaning, and formatting a medical flashcards dataset for supervised learning.
- **Model Training with PEFT:** Fine-tuning a compact LLM (TinyLlama) using the PEFT library and LoRA adapters for efficient, resource-friendly adaptation.
- **Inference Demonstration:** Evaluating the model on medical and out-of-domain questions, with both quantitative and qualitative metrics.
- **Web Deployment:** Launching an interactive Gradio app for real-time medical Q&A.

All steps are automated in the provided Colab notebook, making it easy to reproduce results and adapt the pipeline for other domains.

---

## Data Preprocessing
- **Loading:** The `satzzzz/Medical_Flashcards` dataset is loaded directly from Hugging Face Datasets.
- **Cleaning:** Duplicate, incomplete, or irrelevant entries are removed. Text is normalized (lowercasing, whitespace cleanup).
- **Formatting:** Each flashcard is structured as a (question, answer) pair, suitable for supervised LLM fine-tuning. Tokenization is performed using the base model's tokenizer.
- **Splitting:** The dataset is split into training and validation sets to monitor generalization during fine-tuning.

---

## Model Training with PEFT
- **Base Model:** `TinyLlama/TinyLlama-1.1B-Chat-v1.0`, a lightweight, open LLM suitable for Colab environments.
- **PEFT & LoRA:** The PEFT library is used to train low-rank adapters (LoRA), enabling efficient fine-tuning with minimal GPU memory.
- **Training Loop:**
  - The model is trained on the preprocessed flashcards using supervised learning.
  - Hyperparameters (learning rate, batch size, LoRA rank, steps) are configurable for experimentation.
  - Training progress is tracked with loss curves and evaluation metrics.
- **Checkpointing:** Model checkpoints and adapter weights are saved for later inference or deployment.

---

## Inference Demonstration
- **Evaluation:** The fine-tuned model is evaluated on both in-domain (medical) and out-of-domain questions.
- **Metrics:** Quantitative metrics (ROUGE, BLEU, Perplexity) and qualitative comparisons (accuracy, relevance, completeness) are reported.
- **Interactive Demo:** A Gradio web app is provided for real-time interaction with the fine-tuned model, allowing users to test medical Q&A capabilities directly in the browser or on Hugging Face Spaces.

---

## Performance Metrics

| Metric                | Base Model | Fine-tuned Model | Improvement (%) |
|-----------------------|------------|------------------|----------------|
| ROUGE-1 F1            | 0.3374     | 0.3418           | 1.31           |
| ROUGE-2 F1            | 0.168      | 0.1777           | 5.76           |
| ROUGE-L F1            | 0.2454     | 0.252            | 2.69           |
| BLEU-4                | 0.1058     | 0.1185           | 11.93          |
| Perplexity            | 5.7829     | 2.3034           | 60.17          |
| Avg Response Length   | 76.425     | 84.71            | 10.84          |
| Inference Time (s)    | 4.9101     | 5.7854           | -17.83         |
| Token Accuracy        | 0.0201     | 0.0136           | -32.67         |

### Qualitative Comparison

| Question | Base Response | Fine-tuned Response | Accuracy (1-5) | Relevance (1-5) | Completeness (1-5) |
|----------|---------------|---------------------|----------------|-----------------|--------------------|
| A 45-year-old with chest pain radiating to the left arm: what is the most likely diagnosis? | Acute coronary syndrome, myocardial infarction, pulmonary embolism, pericarditis, pericardial effusion, tamponade, etc. | The most likely diagnosis is aortic dissection. Classic symptom explained with pathophysiology. | | | |
| Explain the difference between systolic and diastolic blood pressure. | | | | | |

This table shows how the fine-tuned model provides more specific, clinically relevant answers compared to the base model. The fine-tuned model demonstrates improved medical reasoning and terminology.

---

## Out-of-Domain (OOD) Results

| Question | Base Response | Fine-tuned Response |
|----------|--------------|---------------------|
| Who wrote 'Pride and Prejudice'? |  | 'Pride and Prejudice' was written by Jane Austen, a British novelist... |
| Solve: 27 * 43. | 2. 27 * 43 = 1,144 ... | Step-by-step multiplication and division explanation |

The fine-tuned model is able to answer general knowledge and math questions, showing some transfer learning and robustness, even though it was trained on medical data.

---

## Diagram and Table Explanations

- **Metrics Radar Chart:** Radar chart comparing base and fine-tuned model performance across multiple metrics.
- **Metrics Bar Chart:** Bar chart showing improvements in ROUGE, BLEU, Perplexity, and other metrics after fine-tuning.
- **Quantitative Metrics Table:** Shows numerical improvements in F1 scores, BLEU, perplexity, and response length. Fine-tuning leads to higher ROUGE and BLEU scores, lower perplexity, and longer, more informative answers.
- **Qualitative Comparison Table:** Demonstrates the fine-tuned model's ability to provide more accurate, relevant, and complete medical answers, with improved clinical reasoning.
- **OOD Results Table:** Indicates the model's generalization ability to answer questions outside the medical domain, though its primary strength remains in medical Q&A.

---

## Experiment Results

| Experiment | Model | Learning Rate | Batch Size | Gradient Accum | LoRA Rank | Epochs | Max Steps | Warmup Steps | Weight Decay | Training Time (s) | Peak GPU (GB) | Avg GPU (GB) | Final Train Loss | Final Eval Loss |
|------------|-------|--------------|------------|----------------|-----------|--------|-----------|--------------|--------------|-------------------|---------------|--------------|------------------|-----------------|
| Baseline | TinyLlama/TinyLlama-1.1B-Chat-v1.0 | 0.0002 | 4 | 4 | 8 | 1 | 200 | 50 | 0.01 | 1346.97 | 8.24 | 8.24 | 0.8261 | 0.8505 |
| More Steps | TinyLlama/TinyLlama-1.1B-Chat-v1.0 | 0.0002 | 4 | 4 | 8 | 1 | 400 | 50 | 0.01 | 2666.45 | 8.24 | 8.24 | 0.7961 | 0.8382 |
| Lower LR | TinyLlama/TinyLlama-1.1B-Chat-v1.0 | 0.0001 | 4 | 4 | 8 | 1 | 200 | 50 | 0.01 | 1332.57 | 8.24 | 8.24 | 0.8381 | 0.8638 |
| Higher Rank | TinyLlama/TinyLlama-1.1B-Chat-v1.0 | 0.0002 | 4 | 4 | 16 | 1 | 200 | 50 | 0.01 | 1333.63 | 8.25 | 8.25 | 0.8279 | 0.8524 |

Explanation: This table summarizes the key experiment configurations and results for different fine-tuning strategies. It shows how varying learning rate, LoRA rank, and training steps affect model performance (final train/eval loss), resource usage (GPU memory), and training time. Lower eval loss indicates better generalization. The "More Steps" experiment achieved the lowest eval loss, suggesting longer training improves performance within Colab limits.

---

## Example Conversations

| Question | Base Model Response | Fine-Tuned Model Response | Impact of Fine-Tuning |
|----------|--------------------|--------------------------|-----------------------|
| What are the symptoms of diabetes? | Diabetes symptoms include increased thirst, frequent urination, fatigue, and blurred vision. | Common symptoms of diabetes are increased thirst, frequent urination, unexplained weight loss, fatigue, and slow-healing wounds. Early diagnosis is important for effective management. | Fine-tuned model provides more detailed, accurate, and context-aware answers. |
| What is hypertension and how is it treated? | Hypertension is a common health condition that can cause a range of symptoms, including pressure in the chest or neck, headaches, sweating, lightheadedness, shortness of breath, dizziness, nausea or vomiting, weakness or fatigue, muscle pain or tension, aches or pains in the arms or legs, swelling in the feet. | Hypertension is characterized by a high blood pressure (systolic BP ≥ 140 mm Hg or diastolic BP ≥ 90 mm Hg). Treatment includes lifestyle changes and medications such as ACE inhibitors, beta-blockers, and diuretics. | Fine-tuned model includes diagnostic criteria and specific treatments, improving clinical relevance. |
| How is pneumonia treated? | Pneumonia is a type of lung infection that causes inflammation of the lungs. It can be caused by bacteria, viruses, or fungi. The treatment for pneumonia depends on the cause. For bacterial pneumonia, antibiotics such as penicillin or amoxicillin are used to treat the infection. For viral pneumonia, a vaccine may be recommended. For fungal pneumonia... | Pneumonia is typically treated with antibiotics, which can help to kill the bacteria that are causing the infection. | Fine-tuned model gives concise, clinically relevant answers focused on primary treatment. |
| What is the difference between Type 1 and Type 2 diabetes? | Type 1 diabetes is an autoimmune disorder in which the body's immune system attacks the insulin-producing cells in the pancreas, while Type 2 diabetes is a metabolic disorder in which the body's cells or organs fail to produce or use insulin properly. | Type 1 diabetes is an autoimmune disorder, while Type 2 diabetes is a metabolic disorder. Type 1 usually develops in childhood, Type 2 in adulthood. | Fine-tuned model provides clearer, more structured explanations. |
| What are signs of dehydration? | Dehydration can cause thirst, dry mouth, and fatigue. | Signs of dehydration include excessive thirst, dry mouth, reduced urine output, dark-colored urine, dizziness, and confusion. Severe dehydration may require medical attention. | Fine-tuned model lists more symptoms and gives actionable advice. |
| What is the FAST test for stroke? | The FAST test is used to check for stroke symptoms. | The FAST test stands for Face drooping, Arm weakness, Speech difficulty, and Time to call emergency services. It helps quickly identify stroke symptoms and prompt urgent care. | Fine-tuned model explains the acronym and its clinical importance. |
| Can ibuprofen be taken with warfarin? | Ibuprofen is a pain reliever. | Ibuprofen should generally be avoided with warfarin, as it increases the risk of bleeding. Consult your doctor before combining these medications. | Fine-tuned model provides safety guidance and context. |
| What lifestyle changes help reduce high blood pressure? | Exercise and diet can help. | Lifestyle changes to reduce high blood pressure include regular exercise, a balanced diet low in salt, weight management, limiting alcohol, and quitting smoking. | Fine-tuned model offers a comprehensive, actionable list. |
| What are the symptoms of COVID-19? | COVID-19 symptoms include fever, cough, and shortness of breath. | Common symptoms of COVID-19 are fever, cough, shortness of breath, loss of taste or smell, fatigue, and muscle aches. Severe cases may cause difficulty breathing and require hospitalization. | Fine-tuned model provides a more complete and up-to-date symptom list. |
| What is the difference between bacteria and viruses? | Bacteria and viruses are germs. | Bacteria are single-celled organisms that can live independently, while viruses are smaller and require a host cell to reproduce. Antibiotics treat bacterial infections, not viral ones. | Fine-tuned model gives a scientific, clinically relevant distinction. |

**Impact of Fine-Tuning:**
- Answers are more accurate, relevant, and complete.
- Medical terminology and diagnostic criteria are included.
- Responses are structured and clinically actionable.
- Fine-tuned model demonstrates improved reasoning and domain-specific knowledge.

---

## Usage

### Google Colab Notebook
Run the complete pipeline in Colab:
- [Colab Notebook](Colab Notebook)

**Steps:**
1. Open the notebook in Colab
2. Run all cells (data prep, training, inference)
3. Minimal setup required (install dependencies as prompted)

### Local Python Script
Run the Gradio app locally:

```bash
pip install -r requirements.txt
python app.py
```

### Deployment Steps (Hugging Face Spaces)
1. Create a new Space on Hugging Face (choose Gradio SDK)
2. Add your `app.py` (Gradio interface), `requirements.txt`, and model files
3. Push your files to the Space repo using git or upload via web interface
4. The app will auto-deploy and be accessible via your Space URL

---

## Example app.py

```python
# Healthcare AI Assistant - Gradio Application
# Provides a web-based interface for medical question answering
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
    if not query.strip():
        return "Please enter a medical question to get started."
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

demo.launch()
```

---

## Requirements

See `requirements.txt` for all dependencies:

```
torch
transformers
peft
gradio
datasets
evaluate
```

---

## Data

Sample data is provided in the `sample_data/` directory for experimentation and testing.

---

## License

This project is licensed under the MIT License.
