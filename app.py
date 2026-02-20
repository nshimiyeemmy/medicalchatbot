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
    """Process medical query and return response from the chatbot."""
    if not query.strip():
        return "Please enter a medical question to get started."
    
    prompt = f"Instruction: {query}\nResponse:"
    input_ids = tokenizer(prompt, return_tensors='pt').input_ids.to(model.device)
    with torch.no_grad():
        output = model.generate(input_ids, max_new_tokens=128)
    decoded = tokenizer.decode(output[0], skip_special_tokens=True)
    response = decoded.split('Response:')[-1].strip()
    return response

# Custom CSS for enhanced styling
custom_css = """
.main-container {
    background: white;
    box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4) !important;
    min-height: 100vh;
}
<<<<<<< HEAD
.content-box {
    background: white;
    padding: 30px;
}

=======

@media (prefers-color-scheme: dark) {
    .main-container {
        background: #181a1b;
    }
    .content-box {
        background: #23272f;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.7);
    }
    .header-text {
        color: #e0e0e0;
    }
    .input-section {
        background: #23272f;
        border-left: 4px solid #667eea;
    }
    .input-section textarea {
        background: #23272f;
        color: #e0e0e0;
        border: 2px solid #444;
    }
    .output-section {
        background: #23272f;
        border-left: 4px solid #764ba2;
    }
    .output-section textarea {
        background: #23272f;
        color: #e0e0e0;
        border: 2px solid #444;
    }
    .info-box {
        background: #222b3a;
        color: #90caf9;
        border-left: 4px solid #2196F3;
    }
    .disclaimer {
        background: #2d2d2d;
        color: #ffb74d;
        border-left: 4px solid #ff9800;
    }
    .submit-button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        color: #fff !important;
    }
    .footer {
        color: #e0e0e0 !important;
    }
}
}

.content-box {
    background: white;
    padding: 30px;
}

>>>>>>> 01013bdb (feat: medicalchatbot)
.header-text {
    text-align: center;
    color: #fff;
    margin-bottom: 30px;
}

.header-text h1 {
    font-size: 2.5em;
    margin-bottom: 10px;
    font-weight: 700;
}

.header-text p {
    font-size: 1.1em;
    opacity: 0.9;
}

.input-section {
    background: #f8f9fa;
    border-radius: 10px;
    padding: 20px;
    margin-bottom: 20px;
    border-left: 4px solid #667eea;
}

.input-section textarea {
    border-radius: 8px;
    border: 2px solid #e0e0e0;
    padding: 12px;
    font-size: 1em;
    transition: border-color 0.3s;
}

.input-section textarea:focus {
    border-color: #667eea;
    outline: none;
}

.submit-button {
    background: black !important;
    width: 50% !important;
    item-align: center !important;
    border: none !important;
    color: white !important;
    font-weight: 600 !important;
    padding: 12px 30px !important;
    margin-left: 25% !important;
    border-radius: 0px !important;
    cursor: pointer !important;
    transition: transform 0.2s, box-shadow 0.2s !important;
}

.submit-button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4) !important;
}

.output-section {
    background: #f0f4ff;
    border-radius: 10px;
    padding: 20px;
    border-left: 4px solid #764ba2;
    min-height: 100px;
}

.output-section textarea {
    background: white;
    border-radius: 8px;
    padding: 12px;
    border: 2px solid #e0e0e0;
}

.info-box {
    background: #e3f2fd;
    border-left: 4px solid #2196F3;
    padding: 15px;
    border-radius: 8px;
    margin-top: 20px;
    font-size: 0.95em;
    color: #1565c0;
}

.disclaimer {
    background: #ffffff;
    border-left: 4px solid #ff9800;
    padding: 15px;
    border-radius: 8px;
    margin-top: 20px;
    font-size: 0.9em;
    color: #e65100;
}
"""

# Create the interface with improved layout
with gr.Blocks(css=custom_css, theme=gr.themes.Soft()) as demo:
    with gr.Column(elem_classes="main-container"):
        # Header Section
        with gr.Column(elem_classes="content-box"):
            with gr.Column(elem_classes="header-text"):
                gr.Markdown("# 🏥 Medical Assistant Chatbot")
                gr.Markdown("Get instant answers to your medical questions by **NSHIMIYE EMMY SOFTWARE**")
            
            # Input Section
            with gr.Column(elem_classes="input-section"):
                gr.Markdown("### Ask Your Question")
                user_input = gr.Textbox(
                    lines=3,
                    placeholder="Type your medical question here... (e.g., 'What are the symptoms of diabetes?')",
                    label="Your Question",
                    show_label=False
                )
            
            # Submit Button
            submit_button = gr.Button("Get Medical Advice", elem_classes="submit-button", size="lg")
            
            # Output Section
            with gr.Column(elem_classes="output-section"):
                gr.Markdown("### Assistant's Response")
                output = gr.Textbox(
                    lines=5,
                    label="Response",
                    interactive=False,
                    show_label=False
                )
            
            # Information boxes
            with gr.Column():
                gr.Markdown("""
                <div class="info-box">
                <b>💡 Tip:</b> Be specific in your questions for better answers. Include relevant symptoms or medical conditions.
                </div>
                """)
                
                gr.Markdown("""
                <div class="disclaimer">
                <b>⚠️ Important Disclaimer:</b> This chatbot is just an assistant and should not replace professional medical advice. Always consult with qualified healthcare professionals for diagnosis and treatment.
                </div>
                """)
        
        # Footer
        #gr.Markdown("---")
        gr.Markdown(
            "<p style='text-align: center; color: black; font-size: 0.9em;'>"
            "Created By Nshimiye Emmy | Version 1.0"
            "</p>"
        )
    
    # Connect the submit button
    submit_button.click(
        fn=medical_chatbot,
        inputs=user_input,
        outputs=output
    )
    
    # Also allow pressing Enter to submit
    user_input.submit(
        fn=medical_chatbot,
        inputs=user_input,
        outputs=output
    )

demo.launch(share=True)
