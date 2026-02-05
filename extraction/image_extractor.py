from pdf2image import convert_from_path
import os


def convert_pdf_to_images(pdf_path, output_folder, dpi=300):

    os.makedirs(output_folder, exist_ok=True)

    pages = convert_from_path(pdf_path, dpi=dpi)

    image_paths = []

    for i, page in enumerate(pages, start=1):
        image_name = f"page_{i}.png"
        image_path = os.path.join(output_folder, image_name)

        page.save(image_path, "PNG")

        image_paths.append({"page": i, "image_path": image_path})

    return image_paths
