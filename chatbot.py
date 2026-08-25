import re
import pandas as pd
import nltk

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ============================================================
# NLTK SETUP
# ============================================================

try:
    stop_words = set(stopwords.words("english"))
except LookupError:
    nltk.download("stopwords")
    stop_words = set(stopwords.words("english"))

try:
    word_tokenize("hello")
except LookupError:
    nltk.download("punkt")

try:
    nltk.data.find("tokenizers/punkt_tab")
except LookupError:
    nltk.download("punkt_tab")


# ============================================================
# TEXT PREPROCESSING
# ============================================================

def preprocess_text(text):

    text = str(text).lower()

    text = re.sub(
        r"[^a-zA-Z0-9\s]",
        "",
        text
    )

    tokens = word_tokenize(text)

    tokens = [
        word
        for word in tokens
        if word not in stop_words
    ]

    return " ".join(tokens)


# ============================================================
# LOAD FAQ DATASET
# ============================================================

try:

    data = pd.read_csv("faq_dataset.csv")

except Exception as e:

    print("ERROR loading faq_dataset.csv:")
    print(e)

    data = pd.DataFrame(
        columns=["question", "answer"]
    )


# ============================================================
# CHECK DATASET
# ============================================================

if not data.empty:

    data["question"] = data["question"].fillna("").astype(str)

    data["answer"] = data["answer"].fillna("").astype(str)

    data["processed_question"] = data[
        "question"
    ].apply(preprocess_text)

else:

    data["processed_question"] = []


# ============================================================
# TF-IDF
# ============================================================

if not data.empty:

    vectorizer = TfidfVectorizer()

    faq_vectors = vectorizer.fit_transform(
        data["processed_question"]
    )

else:

    vectorizer = None
    faq_vectors = None


# ============================================================
# AI TECHNOLOGY ANSWERS
# ============================================================

AI_TECH_ANSWERS = {

    "nlp": """
🧠 **Natural Language Processing (NLP)**

Natural Language Processing is a branch of Artificial Intelligence
that enables computers to understand, process and generate human language.

### Examples of NLP

• Chatbots
• Language Translation
• Sentiment Analysis
• Speech Recognition
• Text Classification
• Question Answering

### In this project

NLP techniques are used to preprocess the user's question by:

1. Converting text to lowercase
2. Removing special characters
3. Tokenizing the sentence
4. Removing stopwords

The processed question is then compared with the FAQ database.
""",


    "tfidf": """
📊 **TF-IDF**

TF-IDF stands for:

**Term Frequency – Inverse Document Frequency**

It is a technique used to convert text into numerical vectors.

### TF – Term Frequency

Measures how frequently a word appears in a document.

### IDF – Inverse Document Frequency

Gives lower importance to words that appear in many documents.

### Formula

**TF-IDF = TF × IDF**

### In this project

TF-IDF converts:

**FAQ questions → Numerical vectors**

The user's question is also converted into a vector.

These vectors are then compared using Cosine Similarity.
""",


    "cosine": """
🔍 **Cosine Similarity**

Cosine Similarity is used to measure how similar two text vectors are.

The value normally ranges from:

**0 → Not similar**

**1 → Completely similar**

### In this chatbot

The user's question is converted into a TF-IDF vector.

Then it is compared with all FAQ question vectors.

The FAQ with the highest Cosine Similarity score is selected as
the best matching question.

### Example

User:

**How can I join the college?**

FAQ:

**How can I apply for admission?**

If their vectors are sufficiently similar, the chatbot returns
the admission answer.
"""
}


# ============================================================
# AI TECHNOLOGY QUESTION DETECTION
# ============================================================

def get_ai_technology_answer(question):

    q = str(question).lower().strip()

    # --------------------------------------------------------
    # NLP
    # --------------------------------------------------------

    if (
        "what is nlp" in q
        or "what is natural language processing" in q
        or "natural language processing" in q
        or "explain nlp" in q
        or q == "nlp"
    ):

        return AI_TECH_ANSWERS["nlp"]


    # --------------------------------------------------------
    # TF-IDF
    # --------------------------------------------------------

    if (
        "what is tf-idf" in q
        or "what is tf idf" in q
        or "what is tfidf" in q
        or "explain tf-idf" in q
        or "explain tf idf" in q
        or "tf-idf" in q
        or "tf idf" in q
        or "tfidf" in q
    ):

        return AI_TECH_ANSWERS["tfidf"]


    # --------------------------------------------------------
    # COSINE SIMILARITY
    # --------------------------------------------------------

    if (
        "what is cosine similarity" in q
        or "explain cosine similarity" in q
        or "cosine similarity" in q
        or q == "cosine"
    ):

        return AI_TECH_ANSWERS["cosine"]


    return None


# ============================================================
# GET MATCH INFORMATION
# ============================================================

def get_match_info(user_question):

    # --------------------------------------------------------
    # AI TECHNOLOGY QUESTIONS
    # --------------------------------------------------------

    ai_answer = get_ai_technology_answer(
        user_question
    )

    if ai_answer:

        return {
            "answer": ai_answer,
            "confidence": 1.0,
            "matched_question": "AI Technology"
        }


    # --------------------------------------------------------
    # Check FAQ database
    # --------------------------------------------------------

    if data.empty or vectorizer is None:

        return {
            "answer": "FAQ database is empty.",
            "confidence": 0.0,
            "matched_question": ""
        }


    # --------------------------------------------------------
    # Preprocess user question
    # --------------------------------------------------------

    processed_question = preprocess_text(
        user_question
    )


    if not processed_question.strip():

        return {
            "answer": "Please enter a valid question.",
            "confidence": 0.0,
            "matched_question": ""
        }


    # --------------------------------------------------------
    # TF-IDF vector
    # --------------------------------------------------------

    user_vector = vectorizer.transform(
        [processed_question]
    )


    # --------------------------------------------------------
    # Cosine similarity
    # --------------------------------------------------------

    similarity_scores = cosine_similarity(
        user_vector,
        faq_vectors
    )


    # --------------------------------------------------------
    # Best match
    # --------------------------------------------------------

    best_match_index = similarity_scores.argmax()

    best_score = float(
        similarity_scores[
            0
        ][
            best_match_index
        ]
    )


    matched_question = data.iloc[
        best_match_index
    ]["question"]


    # --------------------------------------------------------
    # Low confidence
    # --------------------------------------------------------

    if best_score < 0.30:

        return {
            "answer": """
I'm sorry, I couldn't find a suitable answer
in my FAQ database. 🤔

Please try asking your question in a different way.
""",
            "confidence": best_score,
            "matched_question": matched_question
        }


    # --------------------------------------------------------
    # Successful match
    # --------------------------------------------------------

    return {
        "answer": data.iloc[
            best_match_index
        ]["answer"],

        "confidence": best_score,

        "matched_question": matched_question
    }


# ============================================================
# SIMPLE GET RESPONSE FUNCTION
# ============================================================

def get_response(user_question):

    result = get_match_info(
        user_question
    )

    return result["answer"]


# ============================================================
# TERMINAL TEST
# ============================================================

if __name__ == "__main__":

    print()
    print("======================================")
    print("🤖 FAQ AI ASSISTANT")
    print("======================================")
    print()
    print("Type 'exit' to stop.")
    print()

    while True:

        question = input("You: ")

        if question.lower().strip() == "exit":

            print("Chatbot: Goodbye! 👋")

            break

        result = get_match_info(
            question
        )

        print()
        print("Chatbot:")
        print(result["answer"])
        print()
        print(
            f"Confidence: "
            f"{result['confidence'] * 100:.2f}%"
        )
        print()