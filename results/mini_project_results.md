# Mini Project 3 - Test Questions, Retrieval Results and Sample Answers

Document: `sample_notes.pdf` (6 pages, 11 chunks of 120 words)  |  Embedding method: **minilm**  |  Top-k = 3  |  Similarity threshold = 0.25

## Q1. Who popularised the term machine learning and in which year?

**Answer:** Machine learning (ML) is a branch of artificial intelligence in which computers learn patterns from data instead of being programmed with fixed rules. The term was popularised by Arthur Samuel in 1959, who described it as the field of study that gives computers the ability to learn without being explicitly programmed.

**Source page(s):** 1

**Retrieval results:**

| Rank | Page | Similarity | Passage (first 110 characters) |
|---|---|---|---|
| 1 | 1 | 0.655 | 1. What is Machine Learning? Machine learning (ML) is a branch of artificial intelligence in which computers l... |
| 2 | 2 | 0.391 | 2. Supervised Learning Supervised learning uses labelled data, where every training example comes with the cor... |
| 3 | 3 | 0.292 | 3. Unsupervised Learning Unsupervised learning works with data that has no labels. The goal is to discover str... |

## Q2. What are the three main types of machine learning?

**Answer:** There are three main types of machine learning: supervised learning, unsupervised learning and reinforcement learning. Common supervised algorithms include linear regression, logistic regression, decision trees, k-nearest neighbours and support vector machines.

**Source page(s):** 1, 2

**Retrieval results:**

| Rank | Page | Similarity | Passage (first 110 characters) |
|---|---|---|---|
| 1 | 1 | 0.629 | 1. What is Machine Learning? Machine learning (ML) is a branch of artificial intelligence in which computers l... |
| 2 | 2 | 0.598 | 2. Supervised Learning Supervised learning uses labelled data, where every training example comes with the cor... |
| 3 | 1 | 0.455 | the model looks for hidden structure. In reinforcement learning an agent learns by interacting with an environ... |

## Q3. Which task predicts a continuous number such as the price of a house?

**Answer:** Regression predicts a continuous number, for example the price of a house from its size and location. Categorical features such as city names are converted to numbers with one-hot encoding.

**Source page(s):** 2, 6

**Retrieval results:**

| Rank | Page | Similarity | Passage (first 110 characters) |
|---|---|---|---|
| 1 | 2 | 0.343 | 2. Supervised Learning Supervised learning uses labelled data, where every training example comes with the cor... |
| 2 | 6 | 0.255 | 6. Practical Tips Real world data is messy. Data cleaning handles missing values, duplicates and wrong entries... |
| 3 | 1 | 0.246 | the model looks for hidden structure. In reinforcement learning an agent learns by interacting with an environ... |

## Q4. How does the k-nearest neighbours algorithm classify a new point?

**Answer:** The k-nearest neighbours algorithm classifies a new point by looking at the k closest training points and taking a majority vote. The k-means algorithm is the most popular clustering method: it picks k cluster centres, assigns each point to the nearest centre, moves each centre to the mean of its points and repeats until the centres stop changing.

**Source page(s):** 2, 3

**Retrieval results:**

| Rank | Page | Similarity | Passage (first 110 characters) |
|---|---|---|---|
| 1 | 3 | 0.414 | 3. Unsupervised Learning Unsupervised learning works with data that has no labels. The goal is to discover str... |
| 2 | 2 | 0.384 | 2. Supervised Learning Supervised learning uses labelled data, where every training example comes with the cor... |
| 3 | 3 | 0.316 | a few new axes called principal components that capture the largest variance. Association rule learning finds ... |

## Q5. What train and test split is commonly used?

**Answer:** Before training, the dataset is usually split into a training set and a test set. A common split is 80 percent for training and 20 percent for testing.

**Source page(s):** 2

**Retrieval results:**

| Rank | Page | Similarity | Passage (first 110 characters) |
|---|---|---|---|
| 1 | 2 | 0.526 | series of yes or no questions about the features, much like a flowchart. Before training, the dataset is usual... |
| 2 | 2 | 0.266 | 2. Supervised Learning Supervised learning uses labelled data, where every training example comes with the cor... |
| 3 | 4 | 0.231 | data. Underfitting happens when a model is too simple to capture the pattern and performs badly on both. Ways ... |

## Q6. What does Principal Component Analysis do?

**Answer:** Dimensionality reduction reduces the number of features while keeping most of the information. Principal Component Analysis, or PCA, is a widely used technique that projects data onto a few new axes called principal components that capture the largest variance.

**Source page(s):** 3

**Retrieval results:**

| Rank | Page | Similarity | Passage (first 110 characters) |
|---|---|---|---|
| 1 | 3 | 0.614 | 3. Unsupervised Learning Unsupervised learning works with data that has no labels. The goal is to discover str... |
| 2 | 3 | 0.516 | a few new axes called principal components that capture the largest variance. Association rule learning finds ... |
| 3 | 2 | 0.316 | 2. Supervised Learning Supervised learning uses labelled data, where every training example comes with the cor... |

## Q7. How do businesses use clustering?

**Answer:** The k-means algorithm is the most popular clustering method: it picks k cluster centres, assigns each point to the nearest centre, moves each centre to the mean of its points and repeats until the centres stop changing. Businesses use clustering for customer segmentation.

**Source page(s):** 3

**Retrieval results:**

| Rank | Page | Similarity | Passage (first 110 characters) |
|---|---|---|---|
| 1 | 3 | 0.583 | 3. Unsupervised Learning Unsupervised learning works with data that has no labels. The goal is to discover str... |
| 2 | 3 | 0.371 | a few new axes called principal components that capture the largest variance. Association rule learning finds ... |
| 3 | 2 | 0.283 | 2. Supervised Learning Supervised learning uses labelled data, where every training example comes with the cor... |

## Q8. What is overfitting?

**Answer:** Overfitting happens when a model memorises the training data, including its noise, so it scores very well on training data but poorly on new data. Ways to reduce overfitting include collecting more data, using regularisation, simplifying the model and using k-fold cross-validation.

**Source page(s):** 4

**Retrieval results:**

| Rank | Page | Similarity | Passage (first 110 characters) |
|---|---|---|---|
| 1 | 4 | 0.662 | data. Underfitting happens when a model is too simple to capture the pattern and performs badly on both. Ways ... |
| 2 | 4 | 0.566 | 4. Evaluating a Model After training, a model must be evaluated. For classification the confusion matrix count... |
| 3 | 5 | 0.327 | 5. Neural Networks and Deep Learning A neural network is made of layers of connected units called neurons. Eac... |

## Q9. What is the F1 score?

**Answer:** Accuracy is the fraction of all predictions that are correct. The F1 score is the harmonic mean of precision and recall, and is useful when classes are imbalanced.

**Source page(s):** 4

**Retrieval results:**

| Rank | Page | Similarity | Passage (first 110 characters) |
|---|---|---|---|
| 1 | 4 | 0.423 | 4. Evaluating a Model After training, a model must be evaluated. For classification the confusion matrix count... |
| 2 | 2 | 0.238 | series of yes or no questions about the features, much like a flowchart. Before training, the dataset is usual... |
| 3 | 2 | 0.097 | 2. Supervised Learning Supervised learning uses labelled data, where every training example comes with the cor... |

## Q10. What does backpropagation do?

**Answer:** Each neuron multiplies its inputs by weights, adds a bias and passes the result through an activation function such as ReLU or sigmoid. Backpropagation is the algorithm that computes how much each weight contributed to the error by passing the error backwards through the layers.

**Source page(s):** 5

**Retrieval results:**

| Rank | Page | Similarity | Passage (first 110 characters) |
|---|---|---|---|
| 1 | 5 | 0.632 | 5. Neural Networks and Deep Learning A neural network is made of layers of connected units called neurons. Eac... |
| 2 | 5 | 0.319 | of each step; a rate that is too large can make training unstable, while a rate that is too small makes traini... |
| 3 | 1 | 0.318 | the model looks for hidden structure. In reinforcement learning an agent learns by interacting with an environ... |

## Q11. Who won the FIFA World Cup in 2022?  *(not in the document)*

**Answer:** I could not find this in the document.

**Source page(s):** none

**Retrieval results:**

| Rank | Page | Similarity | Passage (first 110 characters) |
|---|---|---|---|
| 1 | 4 | 0.096 | 4. Evaluating a Model After training, a model must be evaluated. For classification the confusion matrix count... |
| 2 | 5 | 0.077 | of each step; a rate that is too large can make training unstable, while a rate that is too small makes traini... |
| 3 | 1 | 0.051 | 1. What is Machine Learning? Machine learning (ML) is a branch of artificial intelligence in which computers l... |

## Q12. What is the capital of Australia?  *(not in the document)*

**Answer:** I could not find this in the document.

**Source page(s):** none

**Retrieval results:**

| Rank | Page | Similarity | Passage (first 110 characters) |
|---|---|---|---|
| 1 | 4 | 0.070 | 4. Evaluating a Model After training, a model must be evaluated. For classification the confusion matrix count... |
| 2 | 2 | 0.042 | 2. Supervised Learning Supervised learning uses labelled data, where every training example comes with the cor... |
| 3 | 3 | 0.023 | a few new axes called principal components that capture the largest variance. Association rule learning finds ... |

## Q13. How do I cook chicken biryani?  *(not in the document)*

**Answer:** I could not find this in the document.

**Source page(s):** none

**Retrieval results:**

| Rank | Page | Similarity | Passage (first 110 characters) |
|---|---|---|---|
| 1 | 1 | 0.074 | the model looks for hidden structure. In reinforcement learning an agent learns by interacting with an environ... |
| 2 | 6 | 0.048 | 6. Practical Tips Real world data is messy. Data cleaning handles missing values, duplicates and wrong entries... |
| 3 | 5 | 0.038 | 5. Neural Networks and Deep Learning A neural network is made of layers of connected units called neurons. Eac... |

