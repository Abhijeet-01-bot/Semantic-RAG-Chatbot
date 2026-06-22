import json

INPUT = "extracted_data/raw_text_blocks.json"
OUTPUT = "extracted_data/final_knowledge_blocks.json"


def build_blocks():
    with open(INPUT, "r", encoding="utf-8") as f:
        data = json.load(f)

    final = []

    for b in data:
        content = b["content"]

        final.append({
            "id": f"{b['source_file']}_{b['page']}",
            "source_file": b["source_file"],
            "page": b["page"],
            "content": content
        })

    with open(OUTPUT, "w", encoding="utf-8") as f:
        json.dump(final, f, indent=2)

    print("Blocks built ✅")


if __name__ == "__main__":
    build_blocks()