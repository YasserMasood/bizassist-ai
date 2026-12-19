import os
import fitz

def load_documents(folder):
    """Extract PDF text page-by-page and split it into overlapping chunks."""
    records = []
    if not os.path.isdir(folder):
        return records
    for filename in sorted(os.listdir(folder)):
        if not filename.lower().endswith(".pdf"):
            continue
        path = os.path.join(folder, filename)
        pdf = fitz.open(path)
        for page_number, page in enumerate(pdf, start=1):
            text = page.get_text("text").strip()
            if not text:
                continue
            for chunk in split_text(text, chunk_size=850, overlap=130):
                records.append({
                    "text": chunk,
                    "source": filename,
                    "page": page_number
                })
        pdf.close()
    return records

def split_text(text, chunk_size=850, overlap=130):
    text = " ".join(text.split())
    if not text:
        return []
    chunks = []
    start = 0
    while start < len(text):
        end = min(start + chunk_size, len(text))
        chunks.append(text[start:end])
        if end == len(text):
            break
        start = max(end - overlap, start + 1)
    return chunks
