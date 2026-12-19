"""
Assignment 3 - Document Retrieval Evaluation

Steps:
 1. Extract text from a small PDF
 2. Create chunks with page references
 3. Generate embeddings
 4. Retrieve the most relevant passages for ten questions
 5. Compare two chunk sizes
 6. Record whether the retrieved passages contain the answer

Run:  python assignment3_evaluation.py
"""
import csv

from rag_utils import Embedder, VectorIndex, extract_pages, make_chunks

PDF_PATH = "sample_notes.pdf"
TOP_K = 3
# (chunk_size in words, overlap in words)
CHUNK_SETTINGS = [(50, 10), (120, 20)]

# Ten test questions: (question, page where the answer is, key phrase that proves the answer)
QUESTIONS = [
    ("Who popularised the term machine learning and in which year?", 1, "Arthur Samuel in 1959"),
    ("What are the three main types of machine learning?", 1, "three main types of machine learning"),
    ("Which task predicts a continuous number such as the price of a house?", 2, "Regression predicts a continuous number"),
    ("How does the k-nearest neighbours algorithm classify a new point?", 2, "majority vote"),
    ("What train and test split is commonly used?", 2, "80 percent for training and 20 percent for testing"),
    ("What does Principal Component Analysis do?", 3, "principal components"),
    ("How do businesses use clustering?", 3, "customer segmentation"),
    ("What is overfitting?", 4, "memorises the training data"),
    ("What is the F1 score?", 4, "harmonic mean of precision and recall"),
    ("What does backpropagation do?", 5, "passing the error backwards"),
]


def evaluate(chunk_size, overlap, pages):
    """Builds an index for one chunk size and tests the ten questions."""
    chunks = make_chunks(pages, chunk_size, overlap)
    index = VectorIndex(chunks, Embedder(), pages)

    # save the chunks with their page numbers
    with open(f"results/chunks_{chunk_size}_words.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["chunk_id", "page", "text"])
        for c in chunks:
            writer.writerow([c["id"], c["page"], c["text"]])

    rows = []
    for number, (question, answer_page, phrase) in enumerate(QUESTIONS, start=1):
        found = index.search(question, TOP_K)
        has_answer = [phrase.lower() in p["text"].lower() for p in found]
        rows.append({
            "no": number,
            "question": question,
            "answer_page": answer_page,
            "retrieved_pages": ", ".join(str(p["page"]) for p in found),
            "top1_score": round(found[0]["score"], 3),
            "answer_in_top1": "Yes" if has_answer[0] else "No",
            "answer_in_top3": "Yes" if any(has_answer) else "No",
            "top1_passage": found[0]["text"],
        })

    with open(f"results/retrieval_{chunk_size}_words.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    top1 = sum(r["answer_in_top1"] == "Yes" for r in rows)
    top3 = sum(r["answer_in_top3"] == "Yes" for r in rows)
    avg_score = sum(r["top1_score"] for r in rows) / len(rows)
    return {"size": chunk_size, "chunks": len(chunks), "top1": top1, "top3": top3,
            "avg_score": avg_score, "rows": rows, "backend": index.embedder.backend}


def main():
    # Step 1: extract text
    pages = extract_pages(PDF_PATH)
    with open("results/extracted_text.txt", "w", encoding="utf-8") as f:
        for number, text in pages:
            f.write(f"--- Page {number} ---\n{text}\n\n")
    print(f"Extracted {len(pages)} pages from {PDF_PATH}")

    # Steps 2-6: chunk, embed, retrieve, compare
    summaries = [evaluate(size, overlap, pages) for size, overlap in CHUNK_SETTINGS]

    # Write the report
    lines = ["# Assignment 3 - Document Retrieval Evaluation\n",
             f"Document: `{PDF_PATH}` ({len(pages)} pages)  |  Embedding method: **{summaries[0]['backend']}**  |  Top-k = {TOP_K}\n",
             "## Chunk size comparison\n",
             "| Chunk size (words) | Number of chunks | Answer in top-1 | Answer in top-3 | Avg top-1 similarity |",
             "|---|---|---|---|---|"]
    for s in summaries:
        lines.append(f"| {s['size']} | {s['chunks']} | {s['top1']}/10 | {s['top3']}/10 | {s['avg_score']:.3f} |")

    for s in summaries:
        lines += [f"\n## Results for chunk size {s['size']} words\n",
                  "| # | Question | Answer page | Retrieved pages | Top-1 score | Answer in top-1? | Answer in top-3? |",
                  "|---|---|---|---|---|---|---|"]
        for r in s["rows"]:
            lines.append(f"| {r['no']} | {r['question']} | {r['answer_page']} | {r['retrieved_pages']} | "
                         f"{r['top1_score']} | {r['answer_in_top1']} | {r['answer_in_top3']} |")

    best = max(summaries, key=lambda s: (s["top3"], s["top1"], s["avg_score"]))
    lines += ["\n## Conclusion\n",
              f"The **{best['size']}-word chunks** gave the best retrieval "
              f"({best['top1']}/10 in top-1 and {best['top3']}/10 in top-3).",
              "Small chunks are more precise but can cut an answer in half; large chunks keep the full "
              "answer together but add extra text that is not needed. "
              "`Answer in top-1/top-3` is checked by looking for the key phrase of the answer inside the retrieved passages."]

    with open("results/assignment3_report.md", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    for s in summaries:
        print(f"Chunk size {s['size']:>3}: {s['chunks']:>2} chunks | top-1 {s['top1']}/10 | "
              f"top-3 {s['top3']}/10 | avg score {s['avg_score']:.3f}")
    print("Report saved in results/assignment3_report.md")


if __name__ == "__main__":
    main()
