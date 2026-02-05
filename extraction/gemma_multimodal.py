from transformers import AutoProcessor, AutoModelForVision2Seq
from PIL import Image
import torch

MODEL_NAME = "google/gemma-3-4b-it"

processor = AutoProcessor.from_pretrained(MODEL_NAME)
model = AutoModelForVision2Seq.from_pretrained(
    MODEL_NAME, device_map="cpu", torch_dtype=torch.float32
)


def extract_structured_from_image(image_path):

    image = Image.open(image_path)

    prompt = """
    Extract all readable text from this page.
    Describe any images, charts, or diagrams.
    If tables exist, summarize their content.

    Return output in JSON with keys:
    text, image_descriptions, tables
    """

    inputs = processor(text=prompt, images=image, return_tensors="pt")

    outputs = model.generate(**inputs, max_new_tokens=500)

    result = processor.decode(outputs[0], skip_special_tokens=True)

    return result
