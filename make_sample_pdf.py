"""Creates sample_notes.pdf - a small text-based study document (6 pages)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak

PAGES = [
    ("1. What is Machine Learning?", [
        "Machine learning (ML) is a branch of artificial intelligence in which computers learn patterns from data instead of being programmed with fixed rules. The term was popularised by Arthur Samuel in 1959, who described it as the field of study that gives computers the ability to learn without being explicitly programmed. Samuel built a checkers-playing program that improved by playing against itself.",
        "There are three main types of machine learning: supervised learning, unsupervised learning and reinforcement learning. In supervised learning the model learns from labelled examples. In unsupervised learning the data has no labels and the model looks for hidden structure. In reinforcement learning an agent learns by interacting with an environment and receiving rewards or penalties for its actions.",
        "A typical machine learning workflow has five steps: collect data, prepare data, choose a model, train the model and evaluate the model. Good results depend more on the quality of the data than on the choice of algorithm.",
    ]),
    ("2. Supervised Learning", [
        "Supervised learning uses labelled data, where every training example comes with the correct answer. It has two main task types. Classification predicts a category, for example deciding whether an email is spam or not spam. Regression predicts a continuous number, for example the price of a house from its size and location.",
        "Common supervised algorithms include linear regression, logistic regression, decision trees, k-nearest neighbours and support vector machines. The k-nearest neighbours algorithm classifies a new point by looking at the k closest training points and taking a majority vote. A decision tree makes predictions by asking a series of yes or no questions about the features, much like a flowchart.",
        "Before training, the dataset is usually split into a training set and a test set. A common split is 80 percent for training and 20 percent for testing. The test set is never used during training, so that it gives an honest estimate of how the model will behave on new data.",
    ]),
    ("3. Unsupervised Learning", [
        "Unsupervised learning works with data that has no labels. The goal is to discover structure that is already hidden in the data. Clustering groups similar items together. The k-means algorithm is the most popular clustering method: it picks k cluster centres, assigns each point to the nearest centre, moves each centre to the mean of its points and repeats until the centres stop changing. Businesses use clustering for customer segmentation.",
        "Dimensionality reduction reduces the number of features while keeping most of the information. Principal Component Analysis, or PCA, is a widely used technique that projects data onto a few new axes called principal components that capture the largest variance.",
        "Association rule learning finds items that often occur together, such as products that are bought in the same shopping basket. Anomaly detection finds rare data points that differ strongly from the rest, which is useful for spotting credit card fraud.",
    ]),
    ("4. Evaluating a Model", [
        "After training, a model must be evaluated. For classification the confusion matrix counts true positives, false positives, true negatives and false negatives. Accuracy is the fraction of all predictions that are correct. Precision is the fraction of predicted positives that are really positive. Recall is the fraction of real positives that the model finds. The F1 score is the harmonic mean of precision and recall, and is useful when classes are imbalanced.",
        "Overfitting happens when a model memorises the training data, including its noise, so it scores very well on training data but poorly on new data. Underfitting happens when a model is too simple to capture the pattern and performs badly on both.",
        "Ways to reduce overfitting include collecting more data, using regularisation, simplifying the model and using k-fold cross-validation. In k-fold cross-validation the data is divided into k parts; the model is trained k times, each time holding out a different part for testing.",
    ]),
    ("5. Neural Networks and Deep Learning", [
        "A neural network is made of layers of connected units called neurons. Each neuron multiplies its inputs by weights, adds a bias and passes the result through an activation function such as ReLU or sigmoid. ReLU outputs zero for negative inputs and the input itself for positive inputs.",
        "Networks are trained with gradient descent, which repeatedly adjusts the weights in the direction that reduces the loss. Backpropagation is the algorithm that computes how much each weight contributed to the error by passing the error backwards through the layers. The learning rate controls the size of each step; a rate that is too large can make training unstable, while a rate that is too small makes training very slow.",
        "Convolutional neural networks, or CNNs, are designed for images. Recurrent neural networks, or RNNs, handle sequences such as text. Transformers, introduced in 2017, use attention and now power most large language models.",
    ]),
    ("6. Practical Tips", [
        "Real world data is messy. Data cleaning handles missing values, duplicates and wrong entries. Feature scaling puts numeric features on a similar range, using standardisation or min-max scaling, which matters for algorithms based on distance such as k-nearest neighbours and k-means. Categorical features such as city names are converted to numbers with one-hot encoding.",
        "Popular Python libraries are NumPy and pandas for data handling, scikit-learn for classic machine learning, and TensorFlow and PyTorch for deep learning.",
        "Bias in training data can lead to unfair models, so datasets should be checked for balance. Models should also be monitored after deployment because real-world data changes over time, a problem known as data drift.",
    ]),
]

styles = getSampleStyleSheet()
body = ParagraphStyle("body", parent=styles["Normal"], fontSize=12, leading=18, spaceAfter=10)

story = []
for i, (title, paras) in enumerate(PAGES):
    story.append(Paragraph(title, styles["Heading1"]))
    story.append(Spacer(1, 8))
    for p in paras:
        story.append(Paragraph(p, body))
    if i < len(PAGES) - 1:
        story.append(PageBreak())

SimpleDocTemplate("sample_notes.pdf", pagesize=A4, title="Machine Learning Basics - Study Notes").build(story)
print("Created sample_notes.pdf")
