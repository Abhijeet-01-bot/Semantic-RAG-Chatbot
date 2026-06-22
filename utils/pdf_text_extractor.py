import pdfplumber
import os
import json

DATA_FOLDER = "data"
OUTPUT_FILE = "extracted_data/raw_text_blocks.json"


def extract_pdf_text():
    os.makedirs("extracted_data", exist_ok=True)

    blocks = []

    for file in os.listdir(DATA_FOLDER):
        if file.endswith(".pdf"):
            path = os.path.join(DATA_FOLDER, file)

            print(f"Processing {file}")

            with pdfplumber.open(path) as pdf:

                for i, page in enumerate(pdf.pages):

                    text = page.extract_text() or ""

                    tables = page.extract_tables()
                    table_text = ""

                    for table in tables:
                        for row in table:
                            row = [(cell or "").replace("\n", " ") for cell in row]
                            table_text += " | ".join(row) + "\n"

                    content = (text + "\n\n" + table_text).strip()

                    if content:
                        blocks.append({
                            "source_file": file,
                            "page": i + 1,
                            "content": content
                        })

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(blocks, f, indent=2)

    print("Extraction complete ✅")


if __name__ == "__main__":
    extract_pdf_text()