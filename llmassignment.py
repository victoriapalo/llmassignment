from google import genai
from google.genai import types
from PIL import Image
from io import BytesIO

# image creation 
client = genai.Client()

prompt = (
    "Create a cool planet with aliens"
)

response = client.models.generate_content(
    model="gemini-2.5-flash-image",
    contents=[prompt],
)

for part in response.candidates[0].content.parts:
    if part.text is not None:
        print(part.text)
    elif part.inline_data is not None:
        image = Image.open(BytesIO(part.inline_data.data))
        image.save("generated_image.png")

# image query 

image_path = input("Enter the path to your image (e.g., galaxy.jpg): ").strip()

with open(image_path, "rb") as f:
    image_bytes = f.read()

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=[
        types.Part.from_bytes(
            data=image_bytes,
            mime_type="image/jpeg",
        ),
        "Describe what you see in this image in detail. "
        "Identify what is going on, what the reasoning behind the colors chosen are, what might be happening in the image"
    ]
)

print(response.text)

# tool functions

def greeting(name: str) -> str:
    return f"Hello {name}! Let's go on a spaceship!"

def au_to_km(au: float) -> float:
    AU_IN_KM = 149_597_870.7
    return au * AU_IN_KM 

def minutes_to_km(minutes: float) -> float:
    km_per_s = 299_792.458
    return minutes * 60.0 * km_per_s

def summarize(text: str, words: int = 100) -> str:
    answer = client.models.generate_content(
        model="gemini-1.5-flash",
        contents=[f"Summarize in about {words} words:\n\n{text}"]
    )
    return answer.text

def planet_name(theme: str = "alien dragon lime green") -> str:
    answer = client.models.generate_content(
        model="gemini-1.5-flash",
        contents=[f"Create a planet name based on this theme: {theme}. Give the name."]
    )
