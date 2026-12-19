"""
rag_utils.py - shared helper code for Week 3 (Assignment 3 + Mini Project 3)

Pipeline:  PDF -> text per page -> chunks (with page number) -> embeddings
           -> retrieve top passages -> generate answer + source pages
"""
import os
import re

import numpy as np
from pypdf import PdfReader

NOT_FOUND = "I could not find this in the document."


# ---------------------------------------------------------------
# 1. Extract text from a PDF (page by page)
# ---------------------------------------------------------------
def extract_pages(pdf_path):
    """Returns a list of (page_number, text). Page numbers start from 1."""
    reader = PdfReader(pdf_path)
    pages = []
    for number, page in enumerate(reader.pages, start=1):
        lines = (page.extract_text() or "").strip().split("\n")
        first = lines[0].strip()
        if len(first.split()) <= 8 and not first.endswith("."):   # looks like a heading
            text = first + "\n" + " ".join(lines[1:])
        else:
            text = " ".join(lines)
        text = re.sub(r"[ \t\r\f]+", " ", text).strip()          # remove extra spaces
        if text:
            pages.append((number, text))
    return pages


# ---------------------------------------------------------------
# 2. Divide the document into chunks (each chunk remembers its page)
# ---------------------------------------------------------------
def make_chunks(pages, chunk_size=100, overlap=20):
    """Splits each page into chunks of `chunk_size` words.
    Neighbouring chunks share `overlap` words so no sentence is lost at the edge."""
    chunks = []
    step = chunk_size - overlap
    for page_number, text in pages:
        words = text.split()
        for start in range(0, len(words), step):
            piece = words[start:start + chunk_size]
            chunks.append({"id": len(chunks), "page": page_number, "text": " ".join(piece)})
            if start + chunk_size >= len(words):
                break
    return chunks


# ---------------------------------------------------------------
# 3. Embeddings
#    Uses sentence-transformers (all-MiniLM-L6-v2) when installed.
#    If it is not installed, falls back to TF-IDF vectors so the code still runs.
# ---------------------------------------------------------------
class Embedder:
    def __init__(self, backend="auto"):
        self.backend = None
        if backend in ("auto", "minilm"):
            try:
                from sentence_transformers import SentenceTransformer
                self.model = SentenceTransformer("all-MiniLM-L6-v2")
                self.backend = "minilm"
            except Exception:
                if backend == "minilm":
                    raise
        if self.backend is None:
            from sklearn.feature_extraction.text import TfidfVectorizer
            self.model = TfidfVectorizer(stop_words="english", sublinear_tf=True)
            self.backend = "tfidf"

        # Minimum similarity needed to say "the document has evidence".
        # Below this value the bot answers "I could not find this in the document."
        self.threshold = 0.25 if self.backend == "minilm" else 0.10

    def knows_question(self, question):
        """TF-IDF fallback only: at least 40% of the question's words must appear in the document.
        (Stops unrelated questions from matching on one common word. MiniLM does not need this.)"""
        if self.backend == "minilm":
            return True
        words = self.model.build_analyzer()(question)
        if not words:
            return False
        known = sum(word in self.model.vocabulary_ for word in words)
        return known / len(words) >= 0.4

    def fit(self, texts):
        if self.backend == "tfidf":  # TF-IDF must learn the vocabulary first
            self.model.fit(texts)

    def encode(self, texts):
        """Returns one normalised vector per text (so dot product = cosine similarity)."""
        if self.backend == "minilm":
            return np.array(self.model.encode(texts, normalize_embeddings=True))
        return self.model.transform(texts).toarray()


# ---------------------------------------------------------------
# 4. Retrieve the most relevant passages
# ---------------------------------------------------------------
class VectorIndex:
    def __init__(self, chunks, embedder, pages=None):
        self.chunks = chunks
        self.embedder = embedder
        self.pages = dict(pages or [])
        embedder.fit([c["text"] for c in chunks])
        self.vectors = embedder.encode([c["text"] for c in chunks])

    def search(self, question, top_k=3):
        query_vector = self.embedder.encode([question])[0]
        scores = self.vectors @ query_vector          # cosine similarity
        best = np.argsort(scores)[::-1][:top_k]
        return [dict(self.chunks[i], score=float(scores[i])) for i in best]


# ---------------------------------------------------------------
# 5. Generate the answer (RAG)
# ---------------------------------------------------------------
def ask_llm(question, passages):
    """Optional: asks an LLM to answer using ONLY the passages.
    Works with any OpenAI-compatible API (OpenRouter, NVIDIA NIM, OpenAI ...).
    Set environment variables:  LLM_API_KEY, LLM_BASE_URL, LLM_MODEL
    Returns None if no key is set or the call fails."""
    api_key = os.getenv("LLM_API_KEY")
    if not api_key:
        return None
    import requests
    base_url = os.getenv("LLM_BASE_URL", "https://openrouter.ai/api/v1")
    model = os.getenv("LLM_MODEL", "openai/gpt-4o-mini")

    context = "\n\n".join(f"[Page {p['page']}] {p['text']}" for p in passages)
    prompt = (
        "Answer the question using ONLY the context below. "
        f"If the context does not contain the answer, reply exactly: {NOT_FOUND}\n\n"
        f"Context:\n{context}\n\nQuestion: {question}\nAnswer:"
    )
    try:
        reply = requests.post(
            f"{base_url}/chat/completions",
            headers={"Authorization": f"Bearer {api_key}"},
            json={"model": model, "messages": [{"role": "user", "content": prompt}], "temperature": 0},
            timeout=60,
        )
        return reply.json()["choices"][0]["message"]["content"].strip()
    except Exception as error:
        print("LLM call failed, using extractive answer instead:", error)
        return None


def extractive_answer(question, index, passages, n_sentences=2):
    """No-LLM fallback: picks the sentences (from the retrieved pages) that best match the question."""
    sentences = []
    for page in sorted({p["page"] for p in passages}):
        sentences += re.split(r"(?<=[.!?])\s+|\n", index.pages[page])
    sentences = [s for s in sentences if len(s.split()) >= 6]   # skip headings / fragments
    vectors = index.embedder.encode(sentences)
    scores = vectors @ index.embedder.encode([question])[0]
    best = sorted(np.argsort(scores)[::-1][:n_sentences])  # keep original order
    return " ".join(sentences[i] for i in best)


def answer_question(question, index, top_k=3):
    """Full RAG step. Returns a dict with: answer, sources (page numbers), passages."""
    passages = index.search(question, top_k)
    # keep passages that pass the threshold AND are close to the best match
    cutoff = max(index.embedder.threshold, 0.6 * passages[0]["score"])
    good = [p for p in passages if p["score"] >= cutoff]

    if not good or not index.embedder.knows_question(question):   # not enough evidence
        return {"answer": NOT_FOUND, "sources": [], "passages": passages}

    answer = ask_llm(question, good) or extractive_answer(question, index, good)
    if NOT_FOUND.lower() in answer.lower():        # LLM itself said it is not in the document
        return {"answer": NOT_FOUND, "sources": [], "passages": passages}

    sources = sorted({p["page"] for p in good})
    return {"answer": answer, "sources": sources, "passages": passages}
