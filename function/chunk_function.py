from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
import io

model = SentenceTransformer("all-MiniLM-L6-v2")


def process_document(uploaded_file):

    pdf = PdfReader(io.BytesIO(uploaded_file.read()))

    original_text = ""

    for page in pdf.pages:
        original_text += page.extract_text() or ""

    words = original_text.split()

    chunks = []
    chunk_size = 500
    overlap = 50

    start = 0

    while start < len(words):

        end = start + chunk_size

        chunk = " ".join(words[start:end])

        chunks.append(chunk)

        start += chunk_size - overlap

    embeddings = model.encode(chunks)

    results = []

    for i, chunk in enumerate(chunks):

        results.append({
            "chunk_id": i + 1,
            "content": chunk,
            "embedding": embeddings[i].tolist()
        })

    return original_text, results