import gradio as gr
from utils.chat_engine import run_chat
from utils.vision_engine import analyze_image

with open("prompts/brand_prompt.txt") as f:
    BRAND_PROMPT = f.read()

with open("prompts/creator_prompt.txt") as f:
    CREATOR_PROMPT = f.read()

def chatbot(role, user_input, image):
    system_prompt = BRAND_PROMPT if role == "Brand" else CREATOR_PROMPT
    image_desc = None

    if image:
        image_desc = analyze_image(image)

    response = run_chat(system_prompt, user_input, image_desc)
    return response

with gr.Blocks() as demo:
    gr.Markdown("## 🤖 Campayn Multimodal AI Assistant")

    role = gr.Radio(["Brand", "Creator"], label="Select Role")

    user_input = gr.Textbox(label="Ask your question")
    image = gr.Image(type="numpy", label="Upload Image (optional)")

    output = gr.Textbox(label="AI Response")

    btn = gr.Button("Ask")
    btn.click(chatbot, inputs=[role, user_input, image], outputs=output)

demo.launch()