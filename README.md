# SMS Spam Text Message Classifier 📩

**A machine learning-based text classification project built using the SMS Spam Collection Dataset.**

---

## Table of Contents

* [About](#about)
* [Features](#features)
* [Repository Structure](#repository-structure)
* [Prerequisites](#prerequisites)
  n* [Installation](#installation)
* [Dataset](#dataset)
* [Run / Usage](#run--usage)
* [How the Classifier Works (High Level)](#how-the-classifier-works-high-level)
* [Model Training / Retrain](#model-training--retrain)
* [Troubleshooting](#troubleshooting)
* [Contributing](#contributing)
* [Acknowledgements](#acknowledgements)

---

## About

This project is a complete end-to-end machine learning solution designed to automatically detect spam messages in SMS text data. It showcases the real-world application of Natural Language Processing (NLP) and classification models to enhance communication safety by filtering out unwanted or malicious messages. The focus is not only on building a predictive model but also on demonstrating the full lifecycle - data cleaning, feature extraction, model training, evaluation, and interactive deployment.

With a clean and modular structure, this project serves as an excellent resource for beginners and intermediate learners aiming to understand how ML is applied to text classification problems.

## Features

* Text preprocessing: lowercasing, tokenization, stopword removal, stemming.
* Machine Learning model for binary classification (Spam vs Ham).
* Streamlit/Flask app to classify custom input messages.
* Pretrained model (`model.pkl`) and vectorizer (`vectorize.pkl`) for quick usage.

## Repository Structure

```
Spam-Text-Message-Classifier/
├─ .gitignore
├─ app.py                # App for user interaction (CLI/Streamlit)
├─ main.ipynb            # Notebook: preprocessing, training, evaluation
├─ model.pkl             # Trained ML model
├─ vectorize.pkl         # Fitted vectorizer
├─ requirements.txt      # Dependencies
└─ README.md
```

## Prerequisites

* Python 3.8+
* Git
* (Optional) Jupyter Notebook for exploring the code

## Installation

```bash
# 1. Clone the repository
git clone https://github.com/debjit11/Spam-Text-Message-Classifier-.git
cd Spam-Text-Message-Classifier-

# 2. Create and activate a virtual environment
python -m venv .venv
# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1
# macOS / Linux
source .venv/bin/activate

# 3. Install dependencies
pip install --upgrade pip
pip install -r requirements.txt
```

## Dataset

The project uses the **SMS Spam Collection Dataset**, which includes labeled messages as `spam` or `ham`.

* If included in the repository, it will be in a `data/` directory.
* If not, download it from Kaggle/UCI ML Repository and place it in `data/`.

## Run / Usage

### Run the App

```bash
# For Streamlit app
streamlit run app.py
```

Enter your message in the input box and get instant prediction: **Spam** or **Ham**.

### Explore via Notebook

```bash
jupyter notebook main.ipynb
```

## How the Classifier Works (High Level)

* **Text Cleaning** → lowercasing, removing punctuation, tokenizing.
* **Stopword Removal & Stemming** using NLTK.
* **Vectorization** using CountVectorizer / TF-IDF.
* **Model Training** (e.g., Naive Bayes, SVM).
* **Prediction** → Classifies new messages as Spam or Ham.

## Model Training / Retrain

1. Open `main.ipynb`.
2. Run all cells to preprocess data and train the model.
3. A new `model.pkl` and `vectorize.pkl` will be generated.

## Troubleshooting

* **Import Errors** → Ensure virtual environment is activated.
* **NLTK Resource Errors** → Download required NLTK data (`stopwords`, `punkt`).
* **App Not Starting** → Check for Streamlit installation.

## Contributing

Contributions are welcome!

1. Fork the repository
2. Create a feature branch: `git checkout -b feat/new-feature`
3. Commit changes and open a PR

## Acknowledgements

* **SMS Spam Collection Dataset** (UCI/Kaggle)
* **Scikit-learn**, **Pandas**, **NLTK**, **Streamlit** for development

---

Happy Classifying! 🚀📩
