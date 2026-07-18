import os
import requests
from dotenv import load_dotenv

load_dotenv()

HF_TOKEN = os.getenv("HF_TOKEN")

API_URL = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-xl-base-1.0"

headers = {
    "Authorization": f"Bearer {HF_TOKEN}"
}


def generate_image(prompt):

    response = requests.post(
        API_URL,
        headers=headers,
        json={"inputs": prompt}
    )

    if response.status_code != 200:
        raise Exception(f"Error: {response.text}")

    return response.content


# ---------- TEST ----------
image = generate_image("A cute golden puppy playing in a park")

with open("generated_image.png", "wb") as f:
    f.write(image)

print("Image generated successfully!")