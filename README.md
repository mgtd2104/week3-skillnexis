# Week 3 – Embeddings, Semantic Search & RAG

**Skill Nexis | Generative AI & LLM Development | Four-Week Learning Program**
Assignment 3 (Document Retrieval Evaluation) + Mini Project 3 (Chat with Your Notes)

---

## Overview

This project builds a small **Retrieval-Augmented Generation (RAG)** system for a text-based PDF.

- **Assignment 3** extracts text from a PDF, splits it into chunks with page references, creates embeddings, retrieves passages for ten questions, compares two chunk sizes, and records whether the retrieved passages contain the answer.
- **Mini Project 3** is a question-answering tool for one study document. It retrieves relevant passages, generates an answer from them, shows the source page numbers, and replies *"I could not find this in the document."* when there is not enough evidence.

## Features

- Text extraction from PDFs, page by page (`pypdf`)
- Overlapping word-based chunks, each stored with its page number
- Sentence embeddings with `all-MiniLM-L6-v2` (`sentence-transformers`)
- Cosine-similarity retrieval of the top 3 passages
- Answer generation from the retrieved passages only
- Source page numbers shown with every answer
- "Not found" reply for questions the document cannot answer
- Chunk-size comparison (50 vs 120 words) with an evaluation report

## Project Structure

```
week3_rag/
├── sample_notes.pdf            # Sample 6-page study document (Machine Learning Basics)
├── make_sample_pdf.py          # Script that created the sample PDF
├── rag_utils.py                # Shared code: extraction, chunking, embeddings, retrieval, answering
├── assignment3_evaluation.py   # Assignment 3: chunk-size comparison on ten questions
├── mini_project_chat.py        # Mini Project 3: Chat with Your Notes
├── requirements.txt
├── README.md
└── results/
    ├── extracted_text.txt          # Extracted text, page by page
    ├── chunks_50_words.csv         # All chunks with page references (50-word chunks)
    ├── chunks_120_words.csv        # All chunks with page references (120-word chunks)
    ├── retrieval_50_words.csv      # Retrieval results for the ten questions (50 words)
    ├── retrieval_120_words.csv     # Retrieval results for the ten questions (120 words)
    ├── assignment3_report.md       # Chunk-size comparison and answer-found results
    └── mini_project_results.md     # Ten test questions, retrieval results, sample answers
```

## How It Works

1. **Extract** – read the text of every PDF page.
2. **Chunk** – split each page into overlapping chunks of words; each chunk keeps its page number.
3. **Embed** – convert all chunks and the question into vectors with `all-MiniLM-L6-v2`.
4. **Retrieve** – rank chunks by cosine similarity and take the top 3.
5. **Answer** – build the answer from the retrieved passages and list their source pages.
6. **Safety check** – if the best similarity is below the threshold, return *"I could not find this in the document."*

## Installation

Requires Python 3.9 or later.

```bash
cd week3_rag
python -m venv venv
venv\Scripts\activate          # Windows
source venv/bin/activate       # Mac / Linux
pip install -r requirements.txt
```

The first run downloads the embedding model, so an internet connection is needed.

## Usage

### Assignment 3 – Document Retrieval Evaluation

```bash
python assignment3_evaluation.py
```

Creates the chunk files, retrieval results and `results/assignment3_report.md`.

### Mini Project 3 – Chat with Your Notes

```bash
python mini_project_chat.py                      # chat with sample_notes.pdf
python mini_project_chat.py your_notes.pdf       # chat with your own text-based PDF
python mini_project_chat.py --demo               # run the test questions and save the results
```

Type a question and press Enter. Type `quit` to exit.

**Example**

```
You: What is overfitting?

Answer : Overfitting happens when a model memorises the training data, including its noise,
         so it scores very well on training data but poorly on new data.
Source : page 4

You: Who won the FIFA World Cup in 2022?

Answer : I could not find this in the document.
```

## Optional: Answers Written by an LLM

By default the answer is made from the best-matching sentences of the retrieved passages.
To let an LLM write the answer (using only the retrieved passages), set these environment variables.
Any OpenAI-compatible API works (OpenRouter, NVIDIA NIM, OpenAI).

```bash
# Windows (PowerShell)
$env:LLM_API_KEY="your-key"
# Mac / Linux
export LLM_API_KEY="your-key"

# Optional
export LLM_BASE_URL="https://openrouter.ai/api/v1"
export LLM_MODEL="openai/gpt-4o-mini"
```

Never write the API key inside a file that you commit to GitHub.

## Evaluation (Assignment 3)

Ten questions are tested against two chunk sizes (50 and 120 words, top-3 retrieval).
For each question the report records the retrieved pages, the similarity score, and whether the
retrieved passages contain the answer (checked with a key phrase of the correct answer).
See `results/assignment3_report.md` for the full tables and the conclusion.

## Configuration

| Setting | File | Default |
|---|---|---|
| Chunk size and overlap for the chat tool | `mini_project_chat.py` (`CHUNK_SIZE`, `OVERLAP`) | 120 / 20 words |
| Number of retrieved passages | `mini_project_chat.py` (`TOP_K`) | 3 |
| "Not found" similarity threshold | `rag_utils.py` (`self.threshold`) | 0.25 |
| Chunk sizes compared | `assignment3_evaluation.py` (`CHUNK_SETTINGS`) | 50 and 120 words |

If the tool answers "not found" for questions that are in the document, lower the threshold.
If it answers unrelated questions, raise it.

## Limitations

- Works only with **text-based PDFs**. Scanned image PDFs need OCR first.
- Chunks do not cross page boundaries, so an answer split across two pages can be missed.
- Without an LLM key, answers are extracted sentences, not newly written text.
- If `sentence-transformers` is not installed, the code falls back to TF-IDF vectors, which match words rather than meaning and give weaker results.

## Tech Stack

Python · pypdf · sentence-transformers · scikit-learn · NumPy · ReportLab (sample PDF only)