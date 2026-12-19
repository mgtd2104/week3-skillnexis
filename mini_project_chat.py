"""
Mini Project 3 - Chat with Your Notes

Ask questions about a text-based PDF. The tool:
  1. loads the PDF and splits it into chunks
  2. retrieves the most relevant passages
  3. generates an answer from those passages
  4. shows the source page numbers
  5. says "I could not find this in the document." when there is no evidence

Run:
    python mini_project_chat.py                      (chat with sample_notes.pdf)
    python mini_project_chat.py my_notes.pdf         (chat with your own PDF)
    python mini_project_chat.py --demo               (runs the test questions and saves results)
"""
import sys

from assignment3_evaluation import QUESTIONS
from rag_utils import Embedder, VectorIndex, answer_question, extract_pages, make_chunks

CHUNK_SIZE = 120   # words per chunk (best size found in Assignment 3)
OVERLAP = 20
TOP_K = 3

# Questions that the sample PDF cannot answer (to test the "not found" behaviour)
UNANSWERABLE = [
    "Who won the FIFA World Cup in 2022?",
    "What is the capital of Australia?",
    "How do I cook chicken biryani?",
]


def load_document(pdf_path):
    pages = extract_pages(pdf_path)
    if not pages:
        sys.exit("No text found. This tool needs a text-based PDF (not a scanned image).")
    chunks = make_chunks(pages, CHUNK_SIZE, OVERLAP)
    return VectorIndex(chunks, Embedder(), pages), len(pages), len(chunks)


def show(result):
    print("\nAnswer :", result["answer"])
    if result["sources"]:
        print("Source : page", ", ".join(str(p) for p in result["sources"]))
    print()


def chat(pdf_path):
    index, n_pages, n_chunks = load_document(pdf_path)
    print(f"Loaded '{pdf_path}': {n_pages} pages, {n_chunks} chunks (embeddings: {index.embedder.backend})")
    print("Ask a question about the document. Type 'quit' to exit.")
    while True:
        question = input("\nYou: ").strip()
        if question.lower() in ("quit", "exit", "q"):
            break
        if question:
            show(answer_question(question, index, TOP_K))


def demo(pdf_path):
    """Runs the ten test questions + three unanswerable ones and saves the results."""
    index, n_pages, n_chunks = load_document(pdf_path)
    backend = index.embedder.backend
    all_questions = [q[0] for q in QUESTIONS] + UNANSWERABLE

    lines = ["# Mini Project 3 - Test Questions, Retrieval Results and Sample Answers\n",
             f"Document: `{pdf_path}` ({n_pages} pages, {n_chunks} chunks of {CHUNK_SIZE} words)  |  "
             f"Embedding method: **{backend}**  |  Top-k = {TOP_K}  |  "
             f"Similarity threshold = {index.embedder.threshold}\n"]

    for number, question in enumerate(all_questions, start=1):
        result = answer_question(question, index, TOP_K)
        kind = "" if number <= len(QUESTIONS) else "  *(not in the document)*"
        lines.append(f"## Q{number}. {question}{kind}\n")
        lines.append(f"**Answer:** {result['answer']}\n")
        sources = ", ".join(str(p) for p in result["sources"]) or "none"
        lines.append(f"**Source page(s):** {sources}\n")
        lines.append("**Retrieval results:**\n")
        lines.append("| Rank | Page | Similarity | Passage (first 110 characters) |")
        lines.append("|---|---|---|---|")
        for rank, p in enumerate(result["passages"], start=1):
            lines.append(f"| {rank} | {p['page']} | {p['score']:.3f} | {p['text'][:110]}... |")
        lines.append("")
        print(f"Q{number}: {question}\n    -> {result['answer'][:90]}  [pages: {sources}]")

    with open("results/mini_project_results.md", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("\nSaved: results/mini_project_results.md")


if __name__ == "__main__":
    args = sys.argv[1:]
    pdf = next((a for a in args if a.endswith(".pdf")), "sample_notes.pdf")
    demo(pdf) if "--demo" in args else chat(pdf)
