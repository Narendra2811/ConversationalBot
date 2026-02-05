# from extraction.image_extractor import convert_pdf_to_images

# pdf_path = "data/sample.pdf"

# pages = convert_pdf_to_images(pdf_path, "data/page_images")

# print(pages)

# from extraction.vision_reader import read_page_image

# vision_text = read_page_image("data/page_images/page_1.png")

# print(vision_text)


# from pdf2image import convert_from_path
# from extraction.gemma_multimodal import extract_structured_from_image

# import os

# pdf_path = "data/sample.pdf"
# output_folder = "data/page_images"

# os.makedirs(output_folder, exist_ok=True)

# pages = convert_from_path(pdf_path, dpi=200)

# for i, page in enumerate(pages, start=1):
#     page.save(f"{output_folder}/page_{i}.png", "PNG")

# print("Pages converted to images")


# result = extract_structured_from_image("data/page_images/page_1.png")

# print(result)


# from pdf2image import convert_from_path
# from extraction.gemma_multimodal import extract_structured_from_image
# import os

# pdf_path = "data/sample_document.pdf"
# output_folder = "data/page_images"

# os.makedirs(output_folder, exist_ok=True)

# # Convert PDF to images
# pages = convert_from_path(pdf_path, dpi=200)

# page_paths = []

# for i, page in enumerate(pages, start=1):
#     path = f"{output_folder}/page_{i}.png"
#     page.save(path, "PNG")
#     page_paths.append(path)

# print("Pages converted to images")

# # Process each page with Gemma 3
# structured_results = []

# for page_path in page_paths:
#     print(f"Processing {page_path} ...")

#     result = extract_structured_from_image(page_path)

#     structured_results.append({
#         "page": page_path,
#         "content": result
#     })

# # Show results
# for item in structured_results:
#     print("\n--- PAGE RESULT ---")
#     print(item["content"])

####################################
# import json
# import os

# from extraction.text_extractor import extract_structured_text
# from chunking.chunker import create_chunks_from_structured

# # Phase 1
# pdf_path = "data/sample.pdf"
# structured_output_path = "output/structured_text.json"
# chunks_output_path = "output/chunks.json"

# os.makedirs("output", exist_ok=True)

# structured_data = extract_structured_text(pdf_path)

# with open(structured_output_path, "w", encoding="utf-8") as f:
#     json.dump(structured_data, f, indent=4, ensure_ascii=False)

# print("✅ Phase 1 done")

# # Phase 2
# chunks = create_chunks_from_structured(structured_data)

# with open(chunks_output_path, "w", encoding="utf-8") as f:
#     json.dump(chunks, f, indent=4, ensure_ascii=False)

# print("✅ Phase 2 done (chunking completed)")

# # Preview few chunks
# for chunk in chunks[:3]:
#     print("\n--- CHUNK ---")
#     print(chunk["chunk_id"])
#     print(chunk["content"][:150], "...")


import json
import os

from extraction.text_extractor import extract_structured_text
from chunking.chunker import create_chunks_from_structured
from vector_store.qdrant_store import store_chunks


pdf_path = "data/sample.pdf"

# Phase 1
structured_data = extract_structured_text(pdf_path)
print("✅ Phase 1 done")

# Phase 2
chunks = create_chunks_from_structured(structured_data)
print("✅ Phase 2 done")

# Phase 3
qdrant_client = store_chunks(chunks)
print("✅ Phase 3 done (stored in Qdrant)")


################
from nomic import embed

query = "sales growth"

# Perform vector search
results = qdrant_client.query(collection_name="pdf_chunks", query_text=query, limit=3)

print("\n🔍 Search Results:")

for r in results:
    print(r.payload["content"][:150], "...")
