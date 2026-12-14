import pymupdf
import re
import json
import os



def clean_text(text):

    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = text.strip()

    return text
pdf_path = "data/raw/1706.03762v7.pdf"

document = pymupdf.open(pdf_path)

pages = []

for page_number, page in enumerate(document):

    raw_text = page.get_text()

    cleaned_text = clean_text(raw_text)

    pages.append({
        "page_number": page_number + 1,
        "raw_text": raw_text,
        "cleaned_text": cleaned_text
    })

document_data = {
    "document_id": "attention_001",
    "filename": "1706.03762v7.pdf",
    "total_pages": len(document),
    "pages": pages
}

os.makedirs("data/processed", exist_ok=True)

output_path = "data/processed/extracted_pages.json"

with open(output_path, "w", encoding="utf-8") as file:

    json.dump(
        document_data,
        file,
        ensure_ascii=False,
        indent=4
    )



print("PDF extraction completed!")
print("Total pages:", len(pages))
print("JSON saved at:", output_path)


# Inspect raw and cleaned text for page 1

page_1 = pages[0]

print("\n--- RAW TEXT ---")
print(repr(page_1["raw_text"][:500]))

print("\n--- CLEANED TEXT ---")
print(repr(page_1["cleaned_text"][:500]))

print("\n--- NEWLINE COMPARISON ---")

print("Raw newlines:",
      page_1["raw_text"].count("\n"))

print("Cleaned newlines:",
      page_1["cleaned_text"].count("\n"))

print("Raw paragraph breaks:",
      page_1["raw_text"].count("\n\n"))

print("Cleaned paragraph breaks:",
      page_1["cleaned_text"].count("\n\n"))

# Inspect text blocks from page 1

page = document[0]

blocks = page.get_text("blocks")

print("\n--- TEXT BLOCK INSPECTION ---")


for i, block in enumerate(blocks):

    block_text = block[4]

    print(f"\nBlock {i + 1}")
    print("Characters:", len(block_text))
    print("Preview:", block_text[:100])
document.close()