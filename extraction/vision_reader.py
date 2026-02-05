from google import genai
from PIL import Image

client = genai.Client(api_key="AIzaSyCykn0zliW-gbpb9fLGTMrfNKZxgikoB_o")


def read_page_image(image_path):

    img = Image.open(image_path)

    prompt = """
    Read all text visible on this page.
    Also describe any charts, tables, or diagrams clearly.
    """

    response = client.models.generate_content(
        model="models/gemini-2.5-computer-use-preview-10-2025", contents=[prompt, img]
    )

    return response.text
