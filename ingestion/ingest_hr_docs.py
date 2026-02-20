import os
from dotenv import load_dotenv

from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_community.document_loaders import PyPDFLoader

# Load environment variables
load_dotenv()

# Resolve project root
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_PATH = os.path.join(PROJECT_ROOT, "data", "hr_policies")
DB_PATH = os.path.join(PROJECT_ROOT, "chroma_db")


def simple_chunk(text, chunk_size=800, overlap=100):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start = end - overlap
    return chunks


def ingest_documents():
    all_text_chunks = []

    for file in os.listdir(DATA_PATH):
        if file.endswith(".pdf"):
            file_path = os.path.join(DATA_PATH, file)
            print(f"Loading PDF: {file}")
            loader = PyPDFLoader(file_path)
            pages = loader.load()

            for page in pages:
                chunks = simple_chunk(page.page_content)
                all_text_chunks.extend(chunks)

    if not all_text_chunks:
        raise RuntimeError("No text extracted from PDFs")

    print(f"Created {len(all_text_chunks)} text chunks")

    embeddings = OpenAIEmbeddings()

    Chroma.from_texts(
        texts=all_text_chunks,
        embedding=embeddings,
        persist_directory=DB_PATH
    )

    print("✅ HR documents successfully ingested into ChromaDB")


if __name__ == "__main__":
    ingest_documents()
