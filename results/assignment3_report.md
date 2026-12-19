# Assignment 3 - Document Retrieval Evaluation

Document: `sample_notes.pdf` (6 pages)  |  Embedding method: **minilm**  |  Top-k = 3

## Chunk size comparison

| Chunk size (words) | Number of chunks | Answer in top-1 | Answer in top-3 | Avg top-1 similarity |
|---|---|---|---|---|
| 50 | 23 | 7/10 | 9/10 | 0.635 |
| 120 | 11 | 8/10 | 10/10 | 0.548 |

## Results for chunk size 50 words

| # | Question | Answer page | Retrieved pages | Top-1 score | Answer in top-1? | Answer in top-3? |
|---|---|---|---|---|---|---|
| 1 | Who popularised the term machine learning and in which year? | 1 | 1, 1, 2 | 0.701 | Yes | Yes |
| 2 | What are the three main types of machine learning? | 1 | 1, 1, 2 | 0.637 | Yes | Yes |
| 3 | Which task predicts a continuous number such as the price of a house? | 2 | 2, 2, 1 | 0.453 | No | Yes |
| 4 | How does the k-nearest neighbours algorithm classify a new point? | 2 | 2, 3, 3 | 0.644 | No | No |
| 5 | What train and test split is commonly used? | 2 | 2, 2, 4 | 0.646 | Yes | Yes |
| 6 | What does Principal Component Analysis do? | 3 | 3, 3, 3 | 0.796 | Yes | Yes |
| 7 | How do businesses use clustering? | 3 | 3, 3, 3 | 0.712 | Yes | Yes |
| 8 | What is overfitting? | 4 | 4, 4, 4 | 0.656 | Yes | Yes |
| 9 | What is the F1 score? | 4 | 4, 2, 4 | 0.533 | Yes | Yes |
| 10 | What does backpropagation do? | 5 | 5, 5, 5 | 0.571 | No | Yes |

## Results for chunk size 120 words

| # | Question | Answer page | Retrieved pages | Top-1 score | Answer in top-1? | Answer in top-3? |
|---|---|---|---|---|---|---|
| 1 | Who popularised the term machine learning and in which year? | 1 | 1, 2, 3 | 0.655 | Yes | Yes |
| 2 | What are the three main types of machine learning? | 1 | 1, 2, 1 | 0.629 | Yes | Yes |
| 3 | Which task predicts a continuous number such as the price of a house? | 2 | 2, 6, 1 | 0.343 | Yes | Yes |
| 4 | How does the k-nearest neighbours algorithm classify a new point? | 2 | 3, 2, 3 | 0.414 | No | Yes |
| 5 | What train and test split is commonly used? | 2 | 2, 2, 4 | 0.526 | Yes | Yes |
| 6 | What does Principal Component Analysis do? | 3 | 3, 3, 2 | 0.614 | Yes | Yes |
| 7 | How do businesses use clustering? | 3 | 3, 3, 2 | 0.583 | Yes | Yes |
| 8 | What is overfitting? | 4 | 4, 4, 5 | 0.662 | No | Yes |
| 9 | What is the F1 score? | 4 | 4, 2, 2 | 0.423 | Yes | Yes |
| 10 | What does backpropagation do? | 5 | 5, 5, 1 | 0.632 | Yes | Yes |

## Conclusion

The **120-word chunks** gave the best retrieval (8/10 in top-1 and 10/10 in top-3).
Small chunks are more precise but can cut an answer in half; large chunks keep the full answer together but add extra text that is not needed. `Answer in top-1/top-3` is checked by looking for the key phrase of the answer inside the retrieved passages.
