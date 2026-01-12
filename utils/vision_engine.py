from openai import OpenAI
from config import OPENAI_API_KEY, MODEL_VISION

client = OpenAI(api_key=OPENAI_API_KEY)

def analyze_image(image_bytes):
    response = client.responses.create(
        model=MODEL_VISION,
        input=[{
            "role": "user",
            "content": [
                {"type": "input_text", "text": "Analyze this image for influencer marketing performance."},
                {"type": "input_image", "image_base64": image_bytes}
            ]
        }]
    )
    return response.output_text